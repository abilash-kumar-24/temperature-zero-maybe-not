"""Send each scenario to a tool-using voice assistant N times at temperature 0 and record
both what it said and what it did (tool name + arguments).

Works with any OpenAI-compatible endpoint that supports tool calling. Examples
(check each provider's model list, as model names change):

  # Google AI Studio (Gemini API free tier)
  export GEMINI_API_KEY=...
  python run.py --target gemini --base-url https://generativelanguage.googleapis.com/v1beta/openai \
      --model <gemini model name> --api-key-env GEMINI_API_KEY --rpm 10

  # Groq free tier (OpenAI's open-weight gpt-oss)
  export GROQ_API_KEY=...
  python run.py --target gpt-oss-120b --base-url https://api.groq.com/openai/v1 \
      --model openai/gpt-oss-120b --api-key-env GROQ_API_KEY --rpm 25

  # Local model via Ollama (pick one that supports tools, e.g. qwen2.5:7b or llama3.1:8b)
  python run.py --target local-qwen --base-url http://localhost:11434/v1 --model qwen2.5:7b

  # Same requests with another assistant definition, only some scenarios
  python run.py ... --assistant assistant_v2.json --ids a1 a2 c3

--rpm keeps you under a free tier's requests-per-minute limit. Rate-limit errors (429)
are retried automatically with back-off.
"""
from __future__ import annotations

import argparse
import json
import os
import time
import urllib.error
import urllib.request
from pathlib import Path

HERE = Path(__file__).parent


class RateLimiter:
    def __init__(self, rpm: float | None):
        self.interval = 60.0 / rpm if rpm else 0.0
        self.last = 0.0

    def wait(self) -> None:
        if self.interval:
            delay = self.last + self.interval - time.monotonic()
            if delay > 0:
                time.sleep(delay)
        self.last = time.monotonic()


def call(base_url: str, api_key: str, body: dict, limiter: RateLimiter, max_retries: int = 8) -> dict:
    data = json.dumps(body).encode()
    url = base_url.rstrip("/") + "/chat/completions"
    for attempt in range(max_retries):
        limiter.wait()
        req = urllib.request.Request(
            url, data=data,
            headers={"Content-Type": "application/json", "Authorization": f"Bearer {api_key}",
                     "User-Agent": "what-makes-applied-ai-better/1.0"},
        )
        try:
            t0 = time.perf_counter()
            with urllib.request.urlopen(req, timeout=180) as r:
                out = json.loads(r.read())
            out["_latency_s"] = round(time.perf_counter() - t0, 3)
            return out
        except urllib.error.HTTPError as e:
            if e.code in (429, 500, 502, 503, 504) and attempt < max_retries - 1:
                retry_after = e.headers.get("Retry-After")
                wait = float(retry_after) if retry_after and retry_after.replace(".", "", 1).isdigit() else min(60, 2 ** attempt * 2)
                print(f"  HTTP {e.code}, waiting {wait:.0f}s")
                time.sleep(wait)
                continue
            raise SystemExit(f"HTTP {e.code}: {e.read().decode(errors='replace')[:500]}")
        except (urllib.error.URLError, TimeoutError) as e:
            if attempt < max_retries - 1:
                print(f"  network error ({e}), retrying")
                time.sleep(2 ** attempt)
                continue
            raise
    raise RuntimeError("unreachable")


def extract(resp: dict) -> dict:
    msg = resp["choices"][0]["message"]
    calls = []
    for tc in msg.get("tool_calls") or []:
        fn = tc.get("function", {})
        raw = fn.get("arguments") or "{}"
        try:
            args = json.loads(raw) if isinstance(raw, str) else raw
        except json.JSONDecodeError:
            args = {"_unparseable": raw}
        calls.append({"name": fn.get("name"), "arguments": args})
    return {
        "text": (msg.get("content") or "").strip(),
        "tool_calls": calls,
        "finish_reason": resp["choices"][0].get("finish_reason"),
        "system_fingerprint": resp.get("system_fingerprint"),
        "latency_s": resp.get("_latency_s"),
    }


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--target", required=True, help="short name for this run; becomes the results file name")
    ap.add_argument("--base-url", required=True)
    ap.add_argument("--model", required=True)
    ap.add_argument("--api-key-env", default="OPENAI_API_KEY")
    ap.add_argument("--n", type=int, default=20, help="runs per scenario")
    ap.add_argument("--rpm", type=float, default=None, help="max requests per minute (free tiers)")
    ap.add_argument("--max-tokens", type=int, default=1024)
    ap.add_argument("--assistant", default="assistant.json", help="system prompt + tools to test")
    ap.add_argument("--ids", nargs="*", help="only run these scenario ids (default: all)")
    args = ap.parse_args()

    api_key = os.getenv(args.api_key_env, "not-needed")
    assistant = json.loads((HERE / args.assistant).read_text())
    scenarios = [json.loads(l) for l in (HERE / "scenarios.jsonl").read_text().splitlines() if l.strip()]
    if args.ids:
        scenarios = [s for s in scenarios if s["id"] in args.ids]
    limiter = RateLimiter(args.rpm)
    out_path = HERE / "results" / f"{args.target}.jsonl"

    total = len(scenarios) * args.n
    print(f"[{args.target}] {len(scenarios)} scenarios x {args.n} runs = {total} requests")
    with out_path.open("w", encoding="utf-8") as f:
        for s in scenarios:
            body = {
                "model": args.model,
                "temperature": 0,
                "max_tokens": args.max_tokens,
                "messages": [
                    {"role": "system", "content": assistant["system_prompt"]},
                    {"role": "user", "content": s["utterance"]},
                ],
                "tools": assistant["tools"],
                "tool_choice": "auto",
            }
            for i in range(args.n):
                row = {"target": args.target, "model": args.model, "scenario": s["id"],
                       "kind": s["kind"], "run": i, **extract(call(args.base_url, api_key, body, limiter))}
                f.write(json.dumps(row, ensure_ascii=False) + "\n")
                f.flush()
            print(f"  {s['id']} done")
    print(f"Saved {out_path}")


if __name__ == "__main__":
    main()

"""Run one experiment against every model in models.json.

  python run_all.py 01-action-stability            # all models you have set up
  python run_all.py 01-action-stability --only qwen-2.5-7b-local gpt-oss-120b-hosted
  python run_all.py 01-action-stability --n 10     # fewer runs per request, for a quick check
  python run_all.py 01-action-stability --assistant assistant_v2.json --ids a1 a2 c3
      # another assistant definition; results are saved as <target>-v2

Hosted models are skipped when their API key isn't set. Local models are skipped when
Ollama isn't running. Then run that experiment's analyze.py.
"""
from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).parent


def ollama_running() -> bool:
    try:
        urllib.request.urlopen("http://localhost:11434/api/tags", timeout=2)
        return True
    except Exception:
        return False


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("experiment", help="experiment folder, e.g. 01-action-stability")
    ap.add_argument("--only", nargs="*", help="targets to run (default: all available)")
    ap.add_argument("--n", type=int, help="runs per request (default: the experiment's own default)")
    ap.add_argument("--assistant", default="assistant.json",
                    help="assistant definition in the experiment folder; assistant_<tag>.json saves results as <target>-<tag>")
    ap.add_argument("--ids", nargs="*", help="only run these scenario ids (default: all)")
    args = ap.parse_args()

    exp = ROOT / args.experiment
    if not (exp / "run.py").exists():
        raise SystemExit(f"No run.py in {exp}")
    models = json.loads((ROOT / "models.json").read_text())["models"]
    local_ok = ollama_running()
    tag = Path(args.assistant).stem.removeprefix("assistant").strip("_-")

    for m in models:
        if args.only and m["target"] not in args.only:
            continue
        key_env = m.get("api_key_env")
        if key_env and not os.getenv(key_env):
            print(f"skip {m['target']}: {key_env} not set ({m['setup']})")
            continue
        if not key_env and not local_ok:
            print(f"skip {m['target']}: Ollama isn't running")
            continue
        target = f"{m['target']}-{tag}" if tag else m["target"]
        cmd = [sys.executable, "run.py", "--target", target, "--base-url", m["base_url"], "--model", m["model"],
               "--assistant", args.assistant]
        if key_env:
            cmd += ["--api-key-env", key_env]
        if m.get("rpm"):
            cmd += ["--rpm", str(m["rpm"])]
        if m.get("max_tokens"):
            cmd += ["--max-tokens", str(m["max_tokens"])]
        if args.n:
            cmd += ["--n", str(args.n)]
        if args.ids:
            cmd += ["--ids", *args.ids]
        print(f"\n=== {m['target']} ({m['family']}) ===")
        result = subprocess.run(cmd, cwd=exp)
        if result.returncode != 0:
            print(f"{m['target']} failed; continuing with the next model. Hint: {m['setup']}")

    print(f"\nDone. Now run: cd {args.experiment} && python3 analyze.py")


if __name__ == "__main__":
    main()

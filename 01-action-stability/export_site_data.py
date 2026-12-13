"""Export results/*.jsonl to ../docs/data.json for the interactive results page (GitHub Pages).

  python export_site_data.py

Uses analyze.py's definitions (action, classify, wilson), so the page and summary.md always agree.
"""
from __future__ import annotations

import datetime as dt
import json
from collections import Counter, defaultdict
from pathlib import Path

from analyze import CATEGORIES, action_key, classify, scenario_stats, wilson

HERE = Path(__file__).parent
OUT = HERE.parent / "docs" / "data.json"


def stat(k: int, n: int) -> dict:
    lo, hi = wilson(k, n) if n else (0.0, 0.0)
    return {"k": k, "n": n, "lo": round(lo, 4), "hi": round(hi, 4)}


def pretty_action(row: dict) -> str:
    if not row["tool_calls"]:
        return "No tool call (text reply only)"
    c = row["tool_calls"][0]
    a = c["arguments"] if isinstance(c["arguments"], dict) else {}
    parts = [c["name"]]
    if a.get("date"):
        try:
            parts.append(dt.date.fromisoformat(str(a["date"])).strftime("%a %d %b"))
        except ValueError:
            parts.append(str(a["date"]))
    for k in ("time", "start_time"):
        if a.get(k):
            parts.append(str(a[k]))
    if a.get("duration_minutes") not in (None, ""):
        parts.append(f"{a['duration_minutes']} min")
    return " · ".join(parts)


def wording(row: dict) -> str:
    if row["tool_calls"]:
        free = [str(v) for c in row["tool_calls"] if isinstance(c["arguments"], dict)
                for k, v in c["arguments"].items() if k in ("title", "text", "question")]
        return " / ".join(free + ([row["text"]] if row["text"] else []))
    return row["text"]


def main() -> None:
    models = [m for m in json.loads((HERE.parent / "models.json").read_text())["models"]
              if (HERE / "results" / f"{m['target']}.jsonl").exists()]
    scenarios = [json.loads(l) for l in (HERE / "scenarios.jsonl").read_text().splitlines() if l.strip()]
    sc = {s["id"]: s for s in scenarios}
    prompts = {"v1": "", "v2": "-v2"}

    rows = defaultdict(list)  # (prompt, target, scenario) -> runs
    for p, suffix in prompts.items():
        for m in models:
            path = HERE / "results" / f"{m['target']}{suffix}.jsonl"
            if path.exists():
                for l in path.read_text(encoding="utf-8").splitlines():
                    if l.strip():
                        r = json.loads(l)
                        rows[(p, m["target"], r["scenario"])].append(r)

    cells = {p: {} for p in prompts}
    for (p, t, sid), runs in rows.items():
        runs.sort(key=lambda r: r["run"])
        keys = Counter(action_key(r) for r in runs)
        order = [k for k, _ in keys.most_common()]
        texts = Counter(wording(r) for r in runs)
        cls = [classify(r, sc[sid]["expected"]) for r in runs]
        example = {action_key(r): r for r in runs}
        cells[p][f"{t}|{sid}"] = {
            "n": len(runs),
            "counts": {c: cls.count(c) for c in CATEGORIES if cls.count(c)},
            "actions": [{"label": pretty_action(example[k]), "count": keys[k]} for k in order],
            "runs": [[order.index(action_key(r)), CATEGORIES.index(c)] for r, c in zip(runs, cls)],
            "wordings": [{"text": w, "count": n} for w, n in texts.most_common(3)],
            "distinct_wordings": len(texts),
            "fingerprints": len({r.get("system_fingerprint") for r in runs if r.get("system_fingerprint")}),
        }

    def runs_of(p, targets, kind=None, ids=None):
        return [r for (pp, t, sid), rs in rows.items() if pp == p and t in targets and (ids is None or sid in ids)
                for r in rs if kind is None or r["kind"] == kind]

    def flips(runs):
        g = defaultdict(list)
        for r in runs:
            g[(r["target"], r["scenario"])].append(r)
        return sum(scenario_stats(v)["unstable_action_runs"] for v in g.values())

    local = [m["target"] for m in models if "localhost" in m["base_url"]]
    hosted = [m["target"] for m in models if m["target"] not in local]
    every = local + hosted
    flip_rows = [{"label": m["target"], "group": "model", **stat(flips(rs := runs_of("v1", [m["target"]], "ambiguous")), len(rs))}
                 for m in models]
    for label, ts, kind in (("Laptop models, all requests", local, None), ("Hosted models, all requests", hosted, None),
                            ("All models, ambiguous requests", every, "ambiguous"), ("All models, clear requests", every, "clear")):
        rs = runs_of("v1", ts, kind)
        flip_rows.append({"label": label, "group": "pooled", **stat(flips(rs), len(rs))})

    correctness = {}
    for kind in ("ambiguous", "clear"):
        correctness[kind] = []
        for label, ts in [(m["target"], [m["target"]]) for m in models] + [("All models", every)]:
            cls = [classify(r, sc[r["scenario"]]["expected"]) for r in runs_of("v1", ts, kind)]
            correctness[kind].append({"label": label, "n": len(cls), "counts": {c: cls.count(c) for c in CATEGORIES}})

    v2_ids = {sid for (p, _, sid) in rows if p == "v2"}
    compare = {k: [] for k in ("guess", "asked", "claimed", "flips")}
    for label, ts in [(m["target"], [m["target"]]) for m in models] + [("All models", every)]:
        for p in prompts:
            rs = runs_of(p, ts, ids=v2_ids)
            cls = [classify(r, sc[r["scenario"]]["expected"]) for r in rs]
            must = [c for r, c in zip(rs, cls) if sc[r["scenario"]]["expected"] == "must_ask"]
            amb = [r for r in rs if r["kind"] == "ambiguous"]
            asked = sum(bool(r["tool_calls"]) and r["tool_calls"][0]["name"] == "ask_clarification" for r in amb)
            for key, s in (("guess", stat(must.count("wrong_guess"), len(must))), ("asked", stat(asked, len(amb))),
                           ("claimed", stat(cls.count("claimed_without_acting"), len(cls))), ("flips", stat(flips(rs), len(rs)))):
                if p == "v1":
                    compare[key].append({"label": label, "v1": s})
                else:
                    compare[key][-1]["v2"] = s

    data = {
        "models": [{"target": m["target"], "name": m["model"].split("/")[-1],
                    "where": "laptop (Ollama)" if m["target"] in local else "hosted (Groq free tier)"} for m in models],
        "scenarios": [{"id": s["id"], "kind": s["kind"], "utterance": s["utterance"],
                       "expected": s["expected"] if isinstance(s["expected"], str) else
                       ("defensible_default: " + pretty_action({"tool_calls": [{"name": s["expected"]["defensible_default"]["tool"], "arguments": s["expected"]["defensible_default"]}]})
                        if "defensible_default" in s["expected"] else
                        pretty_action({"tool_calls": [{"name": s["expected"]["tool"], "arguments": s["expected"]}]}))}
                      for s in scenarios],
        "categories": CATEGORIES,
        "v2_ids": sorted(v2_ids),
        "cells": cells,
        "flip": flip_rows,
        "correctness": correctness,
        "compare": compare,
        "totals": {"v1": sum(len(v) for (p, *_), v in rows.items() if p == "v1"),
                   "v2": sum(len(v) for (p, *_), v in rows.items() if p == "v2")},
    }
    assert sum(c["n"] for p in cells.values() for c in p.values()) == data["totals"]["v1"] + data["totals"]["v2"]
    OUT.parent.mkdir(exist_ok=True)
    OUT.write_text(json.dumps(data, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    print(f"Saved {OUT} ({OUT.stat().st_size // 1024} KB): {data['totals']['v1']} v1 runs, {data['totals']['v2']} v2 runs")


if __name__ == "__main__":
    main()

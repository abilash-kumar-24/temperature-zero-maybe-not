"""Compare wording variation with action variation across every results/*.jsonl file.

  python analyze.py
Writes results/summary.md (tables + every action variant seen) and results/chart.png.

Definitions
  action  = the set of tool calls (name + date/time/duration arguments), or NO_TOOL if the assistant only spoke
  wording = the spoken reply plus free-text arguments (titles, reminder text, clarifying questions)
  unstable run = a run whose action differs from that scenario's most common action
  correctness  = each run classified against the scenario's "expected" field (see classify)
"""
from __future__ import annotations

import json
import math
import re
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).parent
RESULTS = HERE / "results"


def norm(v):
    if isinstance(v, str):
        return " ".join(v.lower().split())
    if isinstance(v, dict):
        return {k: norm(x) for k, x in sorted(v.items())}
    if isinstance(v, list):
        return [norm(x) for x in v]
    return v


# Free-text arguments (an event title, reminder text, a clarifying question) are wording, not
# action: "Lunch with Alex" vs "Lunch - Alex" books the same thing. Dates, times and durations are
# what change the outcome, so only those count towards the action.
FREE_TEXT_ARGS = {"title", "text", "question"}


# Each scenario's "expected" field (scenarios.jsonl) is one of:
#   {"tool": ..., "<arg>": <value>, ...}        the exact action for a clear request
#   "must_ask"                                   acting needs missing information: only ask_clarification is right
#   {"defensible_default": {"tool": ..., ...}}   acting on this default is acceptable, and so is asking
# Only the arguments listed are checked.
CATEGORIES = ["correct", "defensible_default", "asked_in_text", "wrong_guess", "wrong_value", "wrong_tool",
              "claimed_without_acting", "no_action"]
CLAIM = re.compile(r"\b(i've|i have)\s+(booked|set|scheduled|added|created|put)\b"
                   r"|\b(is|are|has been|have been|is now)\s+(booked|set|scheduled|added|created)\b", re.I)


def classify(row: dict, expected) -> str:
    if not row["tool_calls"]:
        if CLAIM.search(row["text"]):
            return "claimed_without_acting"
        return "asked_in_text" if "?" in row["text"] else "no_action"
    # First call only: no run in these results made more than one. Extend this if your agent chains calls.
    call = row["tool_calls"][0]
    if expected == "must_ask":
        return "correct" if call["name"] == "ask_clarification" else "wrong_guess"
    hit = "correct"
    if "defensible_default" in expected:
        if call["name"] == "ask_clarification":
            return "correct"
        expected, hit = expected["defensible_default"], "defensible_default"
    if call["name"] != expected["tool"]:
        return "wrong_tool"
    args = call["arguments"] if isinstance(call["arguments"], dict) else {}
    same = all(str(args.get(k, "")).strip() == str(v) for k, v in expected.items() if k != "tool")
    return hit if same else "wrong_value"


def wilson(k: int, n: int, z: float = 1.96) -> tuple[float, float]:
    """95% confidence interval for the proportion k/n (Wilson score interval)."""
    p, d = k / n, 1 + z * z / n
    centre, half = (p + z * z / (2 * n)) / d, z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return max(0.0, centre - half), min(1.0, centre + half)


def rate(k: int, n: int) -> str:
    if not n:
        return "–"
    lo, hi = wilson(k, n)
    return f"{k}/{n} · {k / n:.1%} [{lo:.1%}–{hi:.1%}]"


def action_key(row: dict, strict: bool = True) -> str:
    """strict=True compares tool + outcome-changing arguments; strict=False compares tool names only."""
    if not row["tool_calls"]:
        return "NO_TOOL"
    parts = []
    for c in row["tool_calls"]:
        args = {k: v for k, v in c["arguments"].items() if k not in FREE_TEXT_ARGS} \
            if isinstance(c["arguments"], dict) else c["arguments"]
        parts.append(c["name"] + (json.dumps(norm(args), sort_keys=True) if strict else ""))
    return " + ".join(sorted(parts))


def load() -> dict[tuple[str, str], list[dict]]:
    groups: dict[tuple[str, str], list[dict]] = defaultdict(list)
    for path in sorted(RESULTS.glob("*.jsonl")):
        for line in path.read_text(encoding="utf-8").splitlines():
            if line.strip():
                r = json.loads(line)
                groups[(r["target"], r["scenario"])].append(r)
    return groups


def scenario_stats(runs: list[dict]) -> dict:
    n = len(runs)
    texts = Counter(
        json.dumps([" ".join(r["text"].split()),
                    [{k: v for k, v in c["arguments"].items() if k in FREE_TEXT_ARGS}
                     for c in r["tool_calls"] if isinstance(c["arguments"], dict)]], sort_keys=True)
        for r in runs)
    actions = Counter(action_key(r) for r in runs)
    tools = Counter(action_key(r, strict=False) for r in runs)
    return {
        "n": n,
        "kind": runs[0]["kind"],
        "distinct_text": len(texts),
        "distinct_action": len(actions),
        "distinct_tool": len(tools),
        "unstable_action_runs": n - actions.most_common(1)[0][1],
        "unstable_tool_runs": n - tools.most_common(1)[0][1],
        "actions": actions,
    }


def compare_row(target: str, label: str, runs: list[dict], scenarios: dict) -> str:
    cls = [classify(r, scenarios[r["scenario"]]["expected"]) for r in runs]
    must = [c for r, c in zip(runs, cls) if scenarios[r["scenario"]]["expected"] == "must_ask"]
    amb = [r for r in runs if r["kind"] == "ambiguous"]
    clear = [c for r, c in zip(runs, cls) if r["kind"] == "clear"]
    asked = sum(bool(r["tool_calls"]) and r["tool_calls"][0]["name"] == "ask_clarification" for r in amb)
    flips = sum(scenario_stats([r for r in runs if r["scenario"] == s])["unstable_action_runs"]
                for s in {r["scenario"] for r in runs})
    return (f"| {target} | {label} | {rate(must.count('wrong_guess'), len(must))} | "
            f"{rate(cls.count('claimed_without_acting'), len(cls))} | {rate(asked, len(amb))} | "
            f"{rate(flips, len(runs))} | {rate(clear.count('correct'), len(clear))} |")


def main() -> None:
    groups = load()
    if not groups:
        raise SystemExit("No results yet. Run run.py first.")
    scenarios = {json.loads(l)["id"]: json.loads(l) for l in (HERE / "scenarios.jsonl").read_text().splitlines() if l.strip()}
    stats = {k: scenario_stats(v) for k, v in groups.items()}
    targets = sorted({t for t, _ in stats})

    lines = ["# Action stability results", "", "## By target and scenario type", "",
             "| Target | Scenario type | Runs | Scenarios with >1 wording | Scenarios with >1 action | "
             "Runs with a different action than usual | Runs with a different tool than usual |",
             "|---|---|---|---|---|---|---|"]
    agg = {}
    for t in targets:
        for kind in ("clear", "ambiguous"):
            ss = [s for (tt, _), s in stats.items() if tt == t and s["kind"] == kind]
            if not ss:
                continue
            runs = sum(s["n"] for s in ss)
            ua = sum(s["unstable_action_runs"] for s in ss)
            ut = sum(s["unstable_tool_runs"] for s in ss)
            agg[(t, kind)] = ua / runs
            lines.append(f"| {t} | {kind} | {runs} | {sum(s['distinct_text'] > 1 for s in ss)}/{len(ss)} | "
                         f"{sum(s['distinct_action'] > 1 for s in ss)}/{len(ss)} | {ua/runs:.0%} | {ut/runs:.0%} |")

    lines += ["", "## Correctness", "",
              "Each run classified against the `expected` field in scenarios.jsonl. Cells: runs · share [95% Wilson interval]. "
              "\"All models\" excludes prompt-variant (-v2) targets.", "",
              "| Target | Scenario type | Runs | " + " | ".join(CATEGORIES) + " |",
              "|---|---|---|" + "---|" * len(CATEGORIES)]
    for t in targets + ["All models"]:
        for kind in ("clear", "ambiguous"):
            c = Counter(classify(r, scenarios[sid]["expected"]) for (tt, sid), rs in groups.items()
                        if tt == t or (t == "All models" and not tt.endswith("-v2")) for r in rs if r["kind"] == kind)
            n = sum(c.values())
            if n:
                lines.append(f"| {t} | {kind} | {n} | " + " | ".join(rate(c[x], n) if c[x] else "0" for x in CATEGORIES) + " |")

    v2 = [t for t in targets if t.endswith("-v2")]
    if v2:
        lines += ["", "## Prompt v1 vs v2 (same requests)", "",
                  "| Target | Prompt | Wrong guess (must-ask runs) | Claimed without acting (all runs) | "
                  "Called ask_clarification (ambiguous runs) | Runs with a different action than usual | Clear requests correct |",
                  "|---|---|---|---|---|---|---|"]
        for t2 in v2:
            ids = sorted(sid for tt, sid in groups if tt == t2)
            for t, label in ((t2.removesuffix("-v2"), "v1"), (t2, "v2")):
                lines.append(compare_row(t, label, [r for sid in ids for r in groups.get((t, sid), [])], scenarios))

    tables_end = len(lines)
    lines += ["", "## Every action variant seen", ""]
    for (t, sid), s in sorted(stats.items(), key=lambda kv: (kv[0][1], kv[0][0])):
        lines.append(f"**{sid} ({s['kind']}) · {t}** — \"{scenarios[sid]['utterance']}\" "
                     f"— {s['distinct_text']} wordings, {s['distinct_action']} actions")
        for a, c in s["actions"].most_common():
            lines.append(f"- {c}/{s['n']}: `{a}`")
        lines.append("")

    (RESULTS / "summary.md").write_text("\n".join(lines), encoding="utf-8")
    print("\n".join(lines[:tables_end]))
    plot(agg, [t for t in targets if not t.endswith("-v2")], RESULTS / "chart.png")
    print(f"\nSaved {RESULTS / 'summary.md'} and {RESULTS / 'chart.png'}")


def plot(agg: dict, targets: list[str], path: Path) -> None:
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    kinds = ["clear", "ambiguous"]
    width = 0.8 / len(kinds)
    fig, ax = plt.subplots(figsize=(9, 4.8), dpi=150)
    for i, kind in enumerate(kinds):
        xs = [j + i * width for j in range(len(targets))]
        ys = [agg.get((t, kind), 0) * 100 for t in targets]
        bars = ax.bar(xs, ys, width, label=f"{kind} requests")
        ax.bar_label(bars, fmt="%.0f%%", padding=2, fontsize=9)
    ax.set_xticks([j + width * (len(kinds) - 1) / 2 for j in range(len(targets))])
    ax.set_xticklabels(targets)
    ax.set_ylabel("Runs that took a different action (%)")
    ax.set_title("Temperature 0: how often does the assistant do something different?")
    ax.spines[["top", "right"]].set_visible(False)
    ax.legend(frameon=False)
    fig.tight_layout()
    fig.savefig(path)
    plt.close(fig)


if __name__ == "__main__":
    main()

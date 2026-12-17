"""Quality per revision round, from agent traces (trace_multi.json / trace_multi_iwf.json).

Usage: python scripts/rounds_report.py runs/abl1/trace_multi_iwf.json [more traces ...]
For every question that was revised, compares the first and the final attempt: in-loop judge mean score
and number of rule-based item-writing flaws. Shows whether revising helps or just oscillates
(Calgary ASEE 2026 found feedback-driven revision oscillating).
"""
from __future__ import annotations

import json
import sys
from collections import defaultdict


def main(paths: list[str]) -> None:
    by_round: dict[int, dict[str, list[float]]] = defaultdict(lambda: defaultdict(list))
    revised = better = worse = 0
    for p in paths:
        for row in json.load(open(p, encoding="utf-8")):
            att = [a for a in row.get("attempts", []) if "iwf_flaws" in a]
            for a in att:
                by_round[a["revision"]]["judge_mean"].append(a["mean"])
                by_round[a["revision"]]["flaws"].append(len(a["iwf_flaws"]))
            if len(att) > 1:
                revised += 1
                d = len(att[-1]["iwf_flaws"]) - len(att[0]["iwf_flaws"])
                better += d < 0
                worse += d > 0
    print("| revision | attempts | judge mean | flaws per question |\n|---|---|---|---|")
    for r in sorted(by_round):
        v = by_round[r]
        print(f"| {r} | {len(v['flaws'])} | {sum(v['judge_mean']) / len(v['judge_mean']):.2f} | "
              f"{sum(v['flaws']) / len(v['flaws']):.2f} |")
    print(f"\nrevised questions: {revised}; fewer flaws at the end: {better}; more flaws: {worse}")


if __name__ == "__main__":
    main(sys.argv[1:])

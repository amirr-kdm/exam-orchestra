"""Bootstrap 95% CI of the difference between systems, from a rescore_scores.json file.

Usage: python scripts/bootstrap_ci.py results/rescore1_rescore_scores.json [--metric mean] [--n 10000]
Questions of all runs are pooled per system; each resample draws questions with replacement per system.
"""
from __future__ import annotations

import argparse
import json
import random
from collections import defaultdict


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("scores")
    ap.add_argument("--metric", default="mean")
    ap.add_argument("--n", type=int, default=10000)
    ap.add_argument("--seed", type=int, default=0)
    a = ap.parse_args()
    data = json.load(open(a.scores, encoding="utf-8"))
    pooled: dict[str, list[float]] = defaultdict(list)
    for key, rows in data.items():  # key = "<run>/<system>"
        system = key.split("/", 1)[1]
        pooled[system] += [float(r[a.metric]) for r in rows if "error" not in r]
    ours = "multi-agent (ours)"

    def avg(xs):
        return sum(xs) / len(xs)
    for other in [s for s in pooled if s != ours]:
        x, y = pooled[ours], pooled[other]
        rng = random.Random(a.seed)  # fresh per comparison: a CI must not depend on which other systems are in the file
        diffs = sorted(avg(rng.choices(x, k=len(x))) - avg(rng.choices(y, k=len(y))) for _ in range(a.n))
        lo, hi = diffs[int(0.025 * a.n)], diffs[int(0.975 * a.n)]
        print(f"{a.metric}: {ours} - {other} = {avg(x) - avg(y):+.3f}  95% CI [{lo:+.3f}, {hi:+.3f}]  "
              f"(n={len(x)} vs {len(y)})")


if __name__ == "__main__":
    main()

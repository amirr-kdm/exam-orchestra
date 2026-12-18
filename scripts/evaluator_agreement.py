"""How much do two LLM evaluators agree? Compares two rescore_scores.json files (same exams, different evaluator).

Usage: python scripts/evaluator_agreement.py results/rescoreQ/rescore_scores.json results/rescoreG/rescore_scores.json
Per metric: Spearman rho, exact agreement, agreement within 1 point, mean difference; and agreement on pass/fail
(Cohen's kappa). Also whether the two evaluators rank the SYSTEMS the same way.
"""
from __future__ import annotations

import json
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from human_eval import spearman  # noqa: E402

METRICS = ["grounded", "correct_answer", "clarity", "distractor_quality", "bloom_match", "mean"]


def load(p):
    out = {}
    for key, rows in json.load(open(p, encoding="utf-8")).items():
        for r in rows:
            if "error" not in r:
                out[(key, r["id"])] = r
    return out


def kappa(x: list[bool], y: list[bool]) -> float | None:
    n = len(x)
    if not n:
        return None
    po = sum(a == b for a, b in zip(x, y)) / n
    px, py = sum(x) / n, sum(y) / n
    pe = px * py + (1 - px) * (1 - py)
    return (po - pe) / (1 - pe) if pe < 1 else None


def main(a_path: str, b_path: str) -> None:
    A, B = load(a_path), load(b_path)
    keys = sorted(set(A) & set(B))
    print(f"questions scored by both: {len(keys)}\n")
    print("| metric | Spearman rho | exact | within 1 | mean A | mean B |\n|---|---|---|---|---|---|")
    for m in METRICS:
        x, y = [float(A[k][m]) for k in keys], [float(B[k][m]) for k in keys]
        rho = spearman(x, y)
        print(f"| {m} | {rho:.2f} | {100 * sum(abs(p - q) < 1e-9 for p, q in zip(x, y)) / len(x):.0f}% | "
              f"{100 * sum(abs(p - q) <= 1 for p, q in zip(x, y)) / len(x):.0f}% | {sum(x) / len(x):.2f} | {sum(y) / len(y):.2f} |"
              if rho is not None else f"| {m} | - | | | | |")
    k = kappa([A[k]["passed"] for k in keys], [B[k]["passed"] for k in keys])
    agree = sum(A[k]["passed"] == B[k]["passed"] for k in keys) / len(keys)
    print(f"\npass/fail agreement: {100 * agree:.0f}%, Cohen's kappa = {k:.2f}" if k is not None else "")
    by_sys = defaultdict(lambda: ([], []))
    for k in keys:
        system = k[0].split("/", 1)[1]
        by_sys[system][0].append(A[k]["mean"])
        by_sys[system][1].append(B[k]["mean"])
    print("\n| system | mean (A) | mean (B) |\n|---|---|---|")
    for system, (x, y) in by_sys.items():
        print(f"| {system} | {sum(x) / len(x):.2f} | {sum(y) / len(y):.2f} |")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])

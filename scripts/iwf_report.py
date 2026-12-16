"""Count rule-based item-writing flaws (IWFs) in saved exams, per system, pooled over runs.

Usage: python scripts/iwf_report.py runs/exp30 runs/exp30c [--out results/iwf1]
Writes iwf_results.md / iwf_results.json and prints a bootstrap 95% CI of the difference in mean
flaws per question (multi-agent minus each baseline; negative = fewer flaws for ours).
No LLM and no GPU needed.
"""
from __future__ import annotations

import argparse
import json
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from exam_orchestra.cli import SYSTEMS  # noqa: E402
from exam_orchestra.iwf import FLAWS, check, summarize  # noqa: E402
from exam_orchestra.schemas import Question  # noqa: E402


def load(runs: list[str]) -> dict[str, list[Question]]:
    pooled: dict[str, list[Question]] = {}
    for run in runs:
        for stem, name in SYSTEMS.items():
            f = Path(run) / f"{stem}.json"
            if f.exists():
                pooled.setdefault(name, []).extend(
                    Question.model_validate(x) for x in json.loads(f.read_text(encoding="utf-8")))
    return pooled


def ci(x: list[int], y: list[int], n: int = 10000, seed: int = 0) -> tuple[float, float, float]:
    rng = random.Random(seed)
    avg = lambda v: sum(v) / len(v)  # noqa: E731
    d = sorted(avg(rng.choices(x, k=len(x))) - avg(rng.choices(y, k=len(y))) for _ in range(n))
    return avg(x) - avg(y), d[int(0.025 * n)], d[int(0.975 * n)]


def main(argv: list[str] | None = None) -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("runs", nargs="+")
    ap.add_argument("--out", default=None)
    a = ap.parse_args(argv)
    pooled = load(a.runs)
    rows = {name: summarize(qs) for name, qs in pooled.items()}
    cols = ["system", "n", "mean flaws", "acceptable (<2) %"] + list(FLAWS)
    md = ["| " + " | ".join(cols) + " |", "|" + "---|" * len(cols)]
    for name, r in rows.items():
        md.append(f"| {name} | {r['n']} | {r['mean_flaws']:.2f} | {r['acceptable_pct']:.0f} | "
                  + " | ".join(f"{r['per_flaw_pct'][f]:.0f}" for f in FLAWS) + " |")
    ours = "multi-agent (ours)"
    counts = {name: [sum(check(q).values()) for q in qs] for name, qs in pooled.items()}
    lines = []
    if ours in counts:
        for other in [s for s in counts if s != ours]:
            m, lo, hi = ci(counts[ours], counts[other])
            lines.append(f"mean flaws: {ours} - {other} = {m:+.2f}  95% CI [{lo:+.2f}, {hi:+.2f}]")
    text = "\n".join(md) + "\n\nFlaw columns are % of questions with that flaw.\n\n" + "\n".join(lines) + "\n"
    print(text)
    if a.out:
        out = Path(a.out)
        out.mkdir(parents=True, exist_ok=True)
        (out / "iwf_results.md").write_text(text, encoding="utf-8")
        per_q = {name: [{"id": q.id, **check(q)} for q in qs] for name, qs in pooled.items()}
        (out / "iwf_results.json").write_text(json.dumps({"summary": rows, "per_question": per_q}, indent=1),
                                              encoding="utf-8")


if __name__ == "__main__":
    main()

"""List candidate examples for the report from saved runs (no LLM).

Usage: python scripts/pick_examples.py results/final/final1 results/final/final2
Prints, per category, the question ids with the facts needed to choose: critic-improved questions
(first vs final options), critic made worse or neutral, judge-caught wrong/double answers that the
reviser fixed, good accepted questions, and flawed no-RAG baseline questions.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from exam_orchestra.iwf import check  # noqa: E402
from exam_orchestra.schemas import Question  # noqa: E402

SYSTEM = {"exam_multi": "multi-agent (ours)", "exam_multi_iwf": "multi-agent + IWF critic",
          "exam_single_rag": "single agent + RAG", "exam_single": "single agent, no RAG"}


def load(run: Path):
    scores = json.load(open(run / "scores.json", encoding="utf-8"))
    out = {}
    for stem, name in SYSTEM.items():
        f = run / f"{stem}.json"
        if f.exists():
            sc = {r["id"]: r for r in scores.get(name, [])}
            for x in json.load(open(f, encoding="utf-8")):
                q = Question.model_validate(x)
                out[(stem, q.stem.strip())] = (q, sc.get(q.id, {}))
    return out


def main(runs):
    for run in map(Path, runs):
        qs = load(run)
        print(f"\n########## {run.name}")
        for tname, stem in (("multi_iwf", "exam_multi_iwf"), ("multi", "exam_multi")):
            for row in json.load(open(run / f"trace_{tname}.json", encoding="utf-8")):
                att = row.get("attempts", [])
                if not att or row["status"] != "accepted":
                    continue
                final = qs.get((stem, (row.get("final_stem") or "").strip()))
                ev = final[1] if final else {}
                first = att[0]
                cat = []
                if any(a.get("critic_fired") for a in att):
                    d = len(att[-1]["iwf_flaws"]) - len(first["iwf_flaws"])
                    cat.append("CRITIC-IMPROVED" if d < 0 else "CRITIC-NEUTRAL/WORSE")
                if first.get("true_options") not in (None, "", first.get("marked_answer")) or \
                        first.get("judge_answer") != first.get("marked_answer"):
                    cat.append("JUDGE-CAUGHT")
                if len(att) == 1 and ev.get("mean", 0) >= 4.8 and not first["iwf_flaws"]:
                    cat.append("GOOD")
                if not cat:
                    continue
                print(f"[{'/'.join(cat)}] {tname} id={final[0].id if final else '?'} topic={row['topic']} "
                      f"attempts={len(att)} flaws {first['iwf_flaws']} -> {att[-1]['iwf_flaws']} "
                      f"judge {first['mean']:.1f}->{att[-1]['mean']:.1f} true={first.get('true_options')} "
                      f"marked={first.get('marked_answer')} eval={ev.get('mean')}")
        for (stem, _), (q, ev) in qs.items():
            if stem == "exam_single":
                f = [k for k, v in check(q).items() if v]
                if f and ev.get("mean", 5) <= 4.2:
                    print(f"[BASELINE-BAD] id={q.id} flaws={f} eval={ev.get('mean')} passed={ev.get('passed')}")


if __name__ == "__main__":
    main(sys.argv[1:])

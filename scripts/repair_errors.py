"""Re-score only the questions whose evaluation failed (an "error" row) in an experiment run's
scores.json, e.g. calls that timed out while the tunnel was down, and rewrite scores.json and
results.json. Generation cost columns (llm_calls, tokens, seconds) are kept from the original run.
The originals are kept as scores.before_repair.json / results.before_repair.json.

    python scripts/repair_errors.py runs/final2 [--config configs/default.yaml]
"""
import argparse
import json
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from exam_orchestra.cli import SYSTEMS, evaluate, summarize  # noqa: E402
from exam_orchestra.config import load_settings  # noqa: E402
from exam_orchestra.ingest import load_chunks  # noqa: E402
from exam_orchestra.llm import Usage  # noqa: E402
from exam_orchestra.schemas import Question  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("run")
    ap.add_argument("--chunks", default="runs/robotics/chunks.json")
    ap.add_argument("--config", default="configs/default.yaml")
    a = ap.parse_args()
    run, s = Path(a.run), load_settings(a.config)
    scores = json.loads((run / "scores.json").read_text(encoding="utf-8"))
    results = json.loads((run / "results.json").read_text(encoding="utf-8"))
    bad = {name: [r["id"] for r in rows if "error" in r] for name, rows in scores.items()}
    print({k: len(v) for k, v in bad.items()})
    if not any(bad.values()):
        print("nothing to repair")
        return
    shutil.copy(run / "scores.json", run / "scores.before_repair.json")
    shutil.copy(run / "results.json", run / "results.before_repair.json")
    chunks = load_chunks(a.chunks)
    by_id = {c.id: c for c in chunks}
    stem_of = {v: k for k, v in SYSTEMS.items()}
    for name, ids in bad.items():
        if not ids:
            continue
        qs = [Question.model_validate(x) for x in
              json.loads((run / f"{stem_of[name]}.json").read_text(encoding="utf-8"))]
        new = {r["id"]: r for r in evaluate(s, chunks, [q for q in qs if q.id in ids], by_id)}
        scores[name] = [new.get(r["id"], r) if "error" in r else r for r in scores[name]]
        old = next(r for r in results if r["system"] == name)
        fresh = summarize(name, old["requested"], qs, scores[name], Usage(), 0)
        for k in ("llm_calls", "tokens", "seconds"):
            fresh[k] = old[k]
        results[results.index(old)] = fresh
        left = sum("error" in r for r in scores[name])
        print(f"{name}: re-scored {len(ids)}, still failing {left}; mean {old['mean_score']} -> {fresh['mean_score']}")
    (run / "scores.json").write_text(json.dumps(scores, indent=1), encoding="utf-8")
    (run / "results.json").write_text(json.dumps(results, indent=1), encoding="utf-8")
    cols = list(results[0])
    md = ["| " + " | ".join(cols) + " |", "|" + "---|" * len(cols)]
    md += ["| " + " | ".join(str(r[c]) for c in cols) + " |" for r in results]
    (run / "results.md").write_text("\n".join(md) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

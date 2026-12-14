# Results

| File | What it is |
|---|---|
| `exp15_results.md` | First run (15 questions), not a fair comparison: systems did not get the same plan. Kept for history. |
| `exp30_results.md`, `exp30_results.json` | Fair run 1 (30 questions per system): summary table as scored at run time. |
| `exp30_scores.json` | Fair run 1: per-question scores. |
| `exp30c_results.md`, `exp30c_results.json` | Fair run 2, after the judge fix: summary table as scored at run time. |
| `exp30c_scores.json` | Fair run 2: per-question scores. |
| `exp30c_trace_multi.json` | Fair run 2: full agent trace of the multi-agent system. |
| `rescore1_rescore_results.md`, `rescore1_rescore_results.json` | Both fair runs re-scored with the frozen evaluator, per run and pooled. These are the numbers in the main README. |
| `rescore1_rescore_scores.json` | Per-question scores of the re-scoring; input to `scripts/bootstrap_ci.py`. |
| `rescore1_run.log` | Console log of the re-scoring run. |
| `invalid_exp30b/` | Invalid run (judge option-parsing bug); kept only for transparency. |

Confidence intervals: `python scripts/bootstrap_ci.py results/rescore1_rescore_scores.json [--metric grounded]`

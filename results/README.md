# Results

| File | What it is |
|---|---|
| `exp15_results.md` | First run (15 questions); not a fair comparison (see docs/EXPERIMENTS.md). Kept for history. |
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
| `abl1/`, `abl2/` | IWF-critic ablation runs (multi-agent with and without the critic, same blueprint). |
| `abl_iwf/`, `abl_iwf2/` | Rule-based flaw counts for abl1 + abl2 (`abl_iwf2` = current rules). |
| `iwf1/`, `iwf2/` | Rule-based flaw counts for exp30 + exp30c (`iwf2` = current rules). |
| `pairwise1/` | Order-swapped pairwise comparison on exp30 + exp30c. |
| `final/final1/`, `final/final2/` | The two final runs: four systems on one blueprint each (exams, traces, scores, log). |
| `final/final_pooled_scores.json` | Qwen scores of both final runs, keyed `<run>/<system>`. |
| `final/pairwise_final/` | Order-swapped pairwise comparison on final1 + final2 (3 systems). |
| `final/rescore_gemma/` | The same final exams re-scored by the second evaluator (Gemma 4 26B). |
| `final/swap1/` | Model swap: every agent Qwen3.8 27B, evaluator Gemma 4 26B (1 run, 4 systems). |
| `final/srag_iwf1/`, `final/srag_iwf2/` | Single agent + RAG + rule-based critic (no LLM judge) on the blueprints of final1 / final2. |
| `final/iwf/` | Rule-based flaw counts of the final runs. |
| `final/analysis.md` | Printed output of every analysis script for the final runs. |
| `final/examples.md` | Six real examples, copied verbatim (with every revision attempt). |
| `final/numbers.json` | Every number used in the README and the Persian report. |

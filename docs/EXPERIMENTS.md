# Experiment log

Course: "Principles of Robot Design" slides (4 PDFs, 919 pages -> 298 chunks, 358 picture slides
described by a vision model). Generator/judge: `gemma4:26b`. Independent evaluator: `Qwen3.8:27b`.
All runs on one RTX 3090 (24 GB) via Ollama.

## Run 1: exp15 (15 questions per system), 13 Dec 2026

| system | delivered | mean | grounded | correct answer | distractors | Bloom match | pass rate | LLM calls | seconds |
|---|---|---|---|---|---|---|---|---|---|
| multi-agent (ours) | 15 | 4.44 | 4.64 | 4.57 | 3.86 | 4.79 | 86% | 40 | 157 |
| single agent + RAG | 15 | 4.43 | 4.47 | 4.60 | 3.73 | 4.80 | 80% | 16 | 76 |
| single agent, no RAG | 15 | 4.72 | 4.80 | 4.87 | 4.00 | 5.00 | 93% | 1 | 20 |

**The simplest baseline "won", and the comparison was not fair.** What we found when reading the questions:

1. **Difficulty confound.** The no-RAG baseline chose its own Bloom levels and wrote only easy questions
   (9 remember, 6 understand, 0 apply/analyze); the multi-agent exam had 6 apply and 3 analyze questions.
   Easy recall questions score high on every rubric item, and "Bloom match" was judged against the level the
   baseline had picked for itself, so it got a perfect 5.00.
2. **Near-duplicates in our system.** The planner put 4-5 questions on some topics; three questions asked the
   same "12 equations, 6 unknowns" fact in different words. Deduplication only caught identical text.
   The multi-agent exam covered 6 topics, the no-RAG one 13.
3. **Lenient judges.** The in-loop Gemma judge accepted 16/16; the Qwen evaluator gave ~4.8 to almost
   everything and almost always 4 for distractors, so 1-2 weak questions move the averages more than
   the systems do. With 15 questions, a 0.01 gap (multi vs single+RAG) is noise.

**Lesson:** an LLM-judged comparison is only meaningful when every system is asked for the same
topics at the same Bloom levels. Otherwise the baseline that writes easier questions looks best.

**Changes for the next run (commit d007d8f):** all three systems share the planner's round-1 blueprint
(same topics and Bloom levels; the no-RAG baseline is scored against the requested level); at most
2 questions per topic; paraphrase-aware deduplication (word overlap of stem + answer); stricter rubric
anchors (5 = flawless); the results table reports Bloom mix and topic count; n raised to 30.

## Run 2: exp30 (30 per system, shared blueprint), 13 Dec 2026

| system | delivered | mean | grounded | correct | distractors | Bloom | Bloom mix (re/un/ap/an) | topics | pass | calls | s |
|---|---|---|---|---|---|---|---|---|---|---|---|
| multi-agent | 30 | 4.60 | 5.00 | 4.83 | 3.83 | 4.67 | 4/7/9/10 | 18 | 93% | 61 | 350 |
| single + RAG | 30 | 4.49 | 4.53 | 4.63 | 3.90 | 4.77 | 4/7/9/10 | 18 | 87% | 30 | 169 |
| single, no RAG | 30 | 4.49 | 4.87 | 4.97 | 3.53 | 4.37 | 4/7/9/10 | 18 | 93% | 1 | 36 |

Fair now (same topics and Bloom mix). The Gemma judge rejected 0/30, including a question with three correct
answers ("which transform keeps parallel lines parallel? -> affine"), so the judge was strengthened.

## Run 3: exp30b - INVALID
The judge's per-option check had a parsing bug (free-text option field, first letter taken), which also hit
the evaluator. Numbers discarded; see LESSONS.md.

## Run 4: exp30c (bug fixed), 13-14 Dec 2026
multi 4.49 / 87%, single+RAG 4.53 / 80%, no-RAG 4.34 / 73% (evaluator rubric at that time).
Judge loop: 3 real catches (all fixed by the reviser), 3 false rejections ("every option is a true fact"),
2 misses. Judge question reworded to "does this option ANSWER the question?".

## Rescore: exp30 + exp30c with the frozen evaluator (rescore1), 14 Dec 2026
See the Results section of the README: pooled 60 questions per system, multi 4.60 / 93%,
single+RAG 4.58 / 92%, no-RAG 4.50 / 88%; no significant difference.

## Earlier pipeline bugs found by small 5-question tests

| test | problem | fix |
|---|---|---|
| v1 | all questions from one slide deck; repeated questions; "Chunk 12" in explanations | planner overview samples every file; sibling questions get distinct sub-points; student-facing explanation rules |
| v2 | one request hung >10 min | cap reply length, turn off hidden "thinking", no silent client retries |
| v3 | 2/5 delivered: model copied the JSON schema back; LaTeX backslashes broke JSON | server-side structured output; show a shape example instead of the raw schema; general escape repair |
| v4 | a wrong marked answer passed the judge | judge must solve the question first; disagreement caps correct_answer at 2 |
| v5 | 5/5 delivered, all answers correct against the slides | - |

## IWF critic ablation: abl1 + abl2, 17-18 Dec 2026
Multi-agent with and without the rule-based IWF critic on the same blueprint (2 runs). Critic: flaws per question
0.85 → 0.22, evaluator mean unchanged (4.62 vs 4.61). One critic fix removed "all" from a correct definition,
so all/every/must were dropped from the absolute-terms rule. Pairwise on exp30 + exp30c (pairwise1): multi-agent vs
single+RAG 8 / 35 / 14 (net -0.11 [-0.26, +0.05]); both beat no-RAG clearly.

## Final experiment: final1, 18 Dec 2026 (night run)
Four systems on one shared blueprint (`experiment --with-critic`), 30 questions each, all delivered, no errors:

| system | mean | grounded | correct | distractors | Bloom | pass | calls | s |
|---|---|---|---|---|---|---|---|---|
| multi-agent | 4.62 | 4.87 | 4.90 | 3.87 | 4.80 | 93% | 72 | 449 |
| multi-agent + IWF critic | 4.66 | 4.87 | 5.00 | 4.07 | 4.80 | 97% | 95 | 388 |
| single + RAG | 4.53 | 4.73 | 4.73 | 3.77 | 4.87 | 90% | 30 | 156 |
| single, no RAG | 4.21 | 4.40 | 4.53 | 3.67 | 4.13 | 70% | 1 | 35 |

Generation took ~18 minutes and the Qwen evaluation ~50 minutes (about 25 s per question).

**final2 lost.** The SSH tunnel to the GPU server dropped during final2 (02:3x UTC, after the multi-agent part):
`openai.APIConnectionError` in the planner. The partial run, the failed downstream logs and the script that waits for
the tunnel are kept in `runs/tunnel_lost_2026-12-18/` (not committed). The final pairwise run, the Gemma second
evaluator and the model swap therefore did not run. To still rest the conclusions on more than 30 questions per system,
the README pools every run scored by the same frozen evaluator: exp30 + exp30c + final1 (90 per system, three systems)
and abl1 + abl2 + final1 for the critic (89 vs 88). All tables and figures are built by `scripts/make_report_assets.py`
and verified by `scripts/check_numbers.py`.

## final2, pairwise_final, rescore_gemma: 18 Dec 2026 (morning, after the tunnel was reopened)
The client now waits for the server instead of failing (`WaitForServer` in `exam_orchestra/llm.py`), and the chain
script skips finished stages. final2 was restarted at 08:54 UTC. At ~09:30 the internet dropped again: the ssh process
stayed alive but its link was dead, so requests hung. The run paused at the call it was on and continued after the
tunnel was reopened; no evaluation row failed (`scripts/repair_errors.py` found nothing to repair). From this a second
fix: a timeout counts as a drop when a short health probe also fails.

final2 (all 30/30, no errors):

| system | mean | grounded | correct | distractors | Bloom | pass | calls | s |
|---|---|---|---|---|---|---|---|---|
| multi-agent | 4.42 | 4.63 | 4.67 | 3.93 | 4.63 | 80% | 68 | 278 |
| multi-agent + IWF critic | 4.46 | 4.60 | 4.57 | 3.87 | 4.67 | 80% | 92 | 372 |
| single + RAG | 4.33 | 4.50 | 4.43 | 3.87 | 4.60 | 80% | 30 | 156 |
| single, no RAG | 4.35 | 4.37 | 4.53 | 3.73 | 4.73 | 77% | 1 | 41 |

Every system scored lower than in final1 and no-RAG did not fall behind: run-to-run noise is as large as the
differences between systems with retrieval, so the results pool runs.

Pairwise on final1 + final2 (170 order-swapped judgements, no errors): critic vs single+RAG 11 / 41 / 6
(net +0.09 [-0.05, +0.22]); critic vs multi 10 / 36 / 10; single+RAG vs multi 8 / 40 / 8. Mostly ties.

Gemma re-scored all 240 final questions: same system order apart from the two multi-agent variants (Gemma means
4.94 vs 4.94), but Gemma gives nearly everything full marks: pass/fail agreement 85%, Cohen's kappa 0.22,
Spearman rho 0.27 on the mean. System-level conclusions hold; per-question scores are evaluator-dependent.

`scripts/bootstrap_ci.py` now reseeds per comparison, so its CIs equal those in the README (before, the 2nd and later
comparisons continued one random stream and differed by ~0.01).

## swap1 and single agent + RAG + critic: 18 Dec 2026 (afternoon)
**swap1** (every agent Qwen3.8 27B, evaluator Gemma 4 26B; the first attempt timed out after 180 s while Qwen planned the
30-question blueprint, rerun with a 600 s timeout): multi 4.90 (29/30 delivered), multi + critic 4.89, single + RAG 4.87,
no-RAG 4.81 (Gemma means; no difference significant, Gemma's ceiling). Rule-based flaws per question: 0.97 / 0.60 / 1.17 /
1.63 — the critic and retrieval help with a different writer too, and Qwen writes more flawed items than Gemma.

**srag_iwf1, srag_iwf2** (`critic-single`): single agent + RAG + the rule-based critic and the reviser, no LLM judge, on the
blueprints of final1 / final2 (rebuilt from their single+RAG exams). 60/60 delivered, ~48 LLM calls per run. Flaws per
question 0.63 → 0.30 vs single + RAG (−0.33 [−0.57, −0.12]), mean 4.43 → 4.33 (n.s.), and multi-agent + critic scores
+0.23 [+0.01, +0.47] higher than it: the critic's rewrites need the judge.

All GPU models were unloaded at the end (keep_alive 0).

## Test-wise student check and option shuffling: 18 Dec 2026
On the 240 final questions the correct letter was A/B/C/D = 21/28/11/0 (multi), 19/30/10/1 (multi + critic),
25/30/5/0 (single + RAG), 1/46/13/0 (no RAG): always answering B scores 47-77%. Always picking the longest option: 22-29%
with RAG, 49% without; the option sharing most words with the others: 26-37%. Fix: `iwf.shuffle_options` after the
Generator, the Reviser and the one-call baseline (deterministic per question id, numeric options ascending, letter
references in the explanation remapped). Applied to the same questions, always answering B drops to 15-35%. The
experiments above were run before this fix.

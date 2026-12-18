<div align="center">

# exam-orchestra

**A multi-agent system that turns course slides into grounded, auditable multiple-choice exams.**

LangGraph orchestration · hybrid RAG · local open-weight LLMs (Gemma 4, Qwen 3.8 via Ollama) · Moodle export

[![tests](https://github.com/amirr-kdm/exam-orchestra/actions/workflows/tests.yml/badge.svg)](https://github.com/amirr-kdm/exam-orchestra/actions/workflows/tests.yml)
![python](https://img.shields.io/badge/python-3.10%2B-blue)
![license](https://img.shields.io/badge/license-MIT-green)

<img src="docs/architecture.png" width="760" alt="Architecture: planner, parallel generators, judge, reviser and a rule-based item-writing-flaw critic, orchestrated by LangGraph">

</div>

## TL;DR

- **Retrieval gives the clear gain.** Pooled over 4 runs (120 questions per system), multi-agent − no-RAG = +0.17 [+0.03, +0.31] (significant), with the largest gaps in grounding +0.31 [+0.08, +0.54] and Bloom match +0.21 [+0.03, +0.39]; single+RAG − no-RAG = +0.11 [-0.04, +0.27] (not significant).
- **Orchestration on top of the same retrieval is not measurably better.** Multi-agent − single+RAG = +0.06 [-0.08, +0.20] (not significant, 120 vs 120 questions); pairwise (final1 + final2) 8 wins / 40 ties / 8 losses, net +0.00 [-0.14, +0.14] (not significant). In the final runs, multi-agent + critic − single+RAG = +0.13 [-0.06, +0.33] (not significant).
- **The rule-based critic removes item-writing flaws without hurting quality.** Over 4 paired runs (119 vs 118 questions), flaws per question 0.62 → 0.18 (difference -0.44 [-0.60, -0.29], significant), questions with fewer than 2 flaws 88% → 99%, while the evaluator's mean moves by +0.01 [-0.10, +0.13] (not significant).
- **The critic needs the judge.** Added to single agent + RAG without an LLM judge (60 questions, same blueprints), the critic still cuts flaws (-0.33 [-0.57, -0.12], significant) but the mean moves by -0.10 [-0.36, +0.16] (not significant), and multi-agent + critic scores +0.23 [+0.01, +0.47] higher (significant), a sign that rewrites without a judge introduce errors nobody catches.
- **Final runs, four systems on one blueprint** (2 runs, 30 questions per system per run): best mean *multi-agent + IWF critic* 4.56 (pass 88%); no-RAG 4.28 (pass 73%).
- **Second evaluator (Gemma)** on 240 shared questions: Spearman ρ = 0.27 on the mean score, pass/fail agreement 85% (Cohen's κ = 0.22); system ranking Qwen multi-agent + IWF critic > multi-agent (ours) > single agent + RAG > single agent, no RAG; Gemma multi-agent (ours) > multi-agent + IWF critic > single agent + RAG > single agent, no RAG (Gemma means 4.94, 4.94, 4.90, 4.78).
- **Bottom line:** retrieval is what makes LLM-written questions grounded; the judge/revise loop catches wrong and double answers that would otherwise reach students (visible in the traces), and the rule-based critic removes give-aways, but on average scores these extra agents do not beat a single agent with the same retrieval, at 2.3-3.1× its LLM calls.

## Contents

- [Why](#why)
- [How it works](#how-it-works)
- [Experiment](#experiment)
- [Results](#results)
- [Examples](#examples)
- [What went wrong on the way](#what-went-wrong-on-the-way)
- [Limitations](#limitations)
- [Quick start](#quick-start)
- [Project layout](#project-layout)

## Why

LLMs can write exam questions, but a single prompt gives questions that drift away from the course,
repeat themselves, mark a wrong option as correct, accept two correct options, and give the answer away
(the longest option, "always/never", a word copied from the stem). Teachers then spend more time checking
than writing. exam-orchestra splits the job across small agents with one job each, lets an orchestrator
control coverage and quality, and makes every accepted question cite the slide it came from.

## How it works

| Agent | Job | Sees |
|---|---|---|
| **Planner** (orchestrator) | Exam blueprint: topics, questions per topic (max 2), Bloom levels; replans uncovered topics | An overview sampled from every slide deck |
| **Generator** | Writes one question per blueprint slot and cites its evidence chunks | Chunks it retrieves for its topic (hybrid BM25 + embeddings) |
| **Judge** | Checks every option ("does it *answer* the question?"), solves the question itself, then scores 5 criteria. A second correct option or a disagreement with the marked answer fails the question | **Only** the cited evidence, so an answer that is not in the slides fails |
| **Reviser** | Rewrites a rejected question from the judge's (or critic's) feedback | Feedback + retrieved chunks |
| **IWF critic** | Rule-based, no LLM: finds 9 classic item-writing flaws and sends an accepted question back once with concrete fixes | The question text |

<p align="center"><img src="docs/img/question_loop.png" width="720" alt="Life of one question: generate, judge, critic, revise"></p>

**Design choices**

- **Agents never call each other.** All control flow lives in two LangGraph graphs: an exam graph
  (plan → fan-out with `Send` → assemble → replan) and a per-question graph (generate → judge → critic → revise).
- **Typed contracts, enforced by the server.** Every agent returns a Pydantic object; Ollama's structured output
  forces the JSON shape. Where code must read a decision, the schema uses enums and fixed keys, never free text.
- **Field order as reasoning order.** The judge must write its per-option checks and its own solution *before*
  the scores, so it cannot score a question it has not solved.
- **Code where code is enough:** question counts, near-duplicate removal (Jaccard on stem + answer), evidence-id
  repair, citations (file + page) and pass/fail rules are deterministic.
- **Full trace:** every judge verdict, option check, score, feedback, critic flag and the options of every attempt
  are saved per question.
- **Model-agnostic:** model and temperature per role live in `configs/*.yaml` (one file swaps generator and evaluator).

<details>
<summary>Data pipeline and infrastructure</summary>

<p align="center"><img src="docs/img/ingest.png" width="760" alt="Ingestion pipeline"></p>

Slides are messy: running headers, page numbers, formula debris, image credits, garbled Persian text layers.
These are removed by rules; slides with little text left are described by a vision model (358 descriptions,
cached per page so a stopped run resumes).

<p align="center"><img src="docs/img/infrastructure.png" width="620" alt="Laptop and GPU server over an SSH tunnel"></p>

One 24 GB GPU holds one large model, so every experiment generates with all systems first and then scores
everything in one evaluation pass.
</details>

## Experiment

<p align="center"><img src="docs/img/experiment_design.png" width="720" alt="Four systems on one shared blueprint, evaluated four ways"></p>

| System | What it removes |
|---|---|
| multi-agent (ours) | nothing: planner + parallel generators + judge/revise loop + replanning |
| multi-agent + IWF critic | nothing; adds the rule-based critic to the loop |
| single agent + RAG | judge, reviser and replanning (same blueprint, same grounded generator) |
| single agent, no RAG | everything: one call writes the whole exam from a slide overview |

**Fairness rule.** All systems get the *same* blueprint (topics and Bloom levels) from the planner's first round,
and each question is scored against the level it was asked for. Without this, the one-call baseline wrote only
easy recall questions and "won" our first comparison.

**Four ways of measuring**, because one LLM score is not enough:

1. **Frozen rubric evaluator** — Qwen3.8 27B (a different model family from the Gemma generator, against
   self-preference), 5 criteria scored 1-5, prompt frozen since 14 Dec 2026 so changes to the in-loop judge never
   move the ruler. A question passes with mean ≥ 4, grounded ≥ 4 and correct answer ≥ 4.
2. **Pairwise comparison** — for each shared blueprint slot, the evaluator sees two systems' questions side by
   side, twice with the order swapped; a win counts only if it wins in both orders.
3. **Second evaluator** — Gemma 4 26B re-scores the same exams, to check how much the conclusions depend on the judge.
4. **Rule-based item-writing flaws (IWF)** — 10 objective flaws from the item-writing literature, no LLM.

Statistics: bootstrap 95% confidence intervals (10,000 resamples) of every difference.

## Results

All scores come from the same frozen evaluator (Qwen3.8 27B, rubric frozen on 14 Dec 2026), scale 1-5; a question passes with mean, grounded and correct answer all ≥ 4. Bootstrap 95% CIs, 10,000 resamples; **bold** = the interval excludes 0.

### 1. Multi-agent vs single agent, every run with the frozen evaluator (120 questions per system)

Runs exp30, exp30c, final1, final2; in every run the three systems share one blueprint.

| System | n | mean | grounded | correct answer | clarity | distractors | Bloom match | pass rate |
|---|---|---|---|---|---|---|---|---|
| multi-agent (ours) | 120 | 4.56 | 4.83 | 4.79 | 4.49 | 3.93 | 4.74 | 90% |
| single agent + RAG | 120 | 4.50 | 4.70 | 4.67 | 4.53 | 3.86 | 4.77 | 88% |
| single agent, no RAG | 120 | 4.39 | 4.53 | 4.65 | 4.51 | 3.73 | 4.53 | 81% |

| Difference (95% CI) | mean | grounded | correct answer | distractors | Bloom match |
|---|---|---|---|---|---|
| multi-agent (ours) − single agent + RAG | +0.06 [-0.08, +0.20] | +0.13 [-0.07, +0.35] | +0.12 [-0.09, +0.36] | +0.07 [-0.07, +0.22] | -0.03 [-0.16, +0.11] |
| multi-agent (ours) − single agent, no RAG | **+0.17 [+0.03, +0.31]** | **+0.31 [+0.08, +0.54]** | +0.14 [-0.08, +0.36] | **+0.20 [+0.06, +0.33]** | **+0.21 [+0.03, +0.39]** |
| single agent + RAG − single agent, no RAG | +0.11 [-0.04, +0.27] | +0.17 [-0.09, +0.44] | +0.02 [-0.23, +0.26] | +0.12 [-0.01, +0.27] | **+0.23 [+0.07, +0.42]** |

### 2. Ablation of the IWF critic (119 vs 118 questions)

Runs abl1, abl2, final1, final2; with and without the critic on the same blueprint in every run.

| System | n | mean | grounded | correct answer | clarity | distractors | Bloom match | pass rate |
|---|---|---|---|---|---|---|---|---|
| multi-agent (ours) | 119 | 4.57 | 4.83 | 4.80 | 4.55 | 3.91 | 4.76 | 90% |
| multi-agent + IWF critic | 118 | 4.58 | 4.85 | 4.83 | 4.59 | 3.92 | 4.72 | 91% |

| Difference (95% CI) | mean | grounded | correct answer | distractors | Bloom match |
|---|---|---|---|---|---|
| multi-agent + IWF critic − multi-agent (ours) | +0.01 [-0.10, +0.13] | +0.02 [-0.15, +0.18] | +0.03 [-0.15, +0.21] | +0.02 [-0.13, +0.16] | -0.04 [-0.18, +0.08] |

Rule-based flaws per question: 0.62 → 0.18 (difference -0.44 [-0.60, -0.29]); questions with fewer than 2 flaws: 88% → 99%.

### 2b. Does the critic need the multi-agent loop? (60 questions)

Single agent + RAG + the same rule-based critic, with no LLM judge: a flagged question goes to the reviser. Run on the blueprints of final1 + final2 and compared with the systems of those runs.

| System | n | mean | grounded | correct answer | pass rate | flaws / question | acceptable (<2 flaws) | LLM calls / run |
|---|---|---|---|---|---|---|---|---|
| single agent + RAG | 60 | 4.43 | 4.62 | 4.58 | 85% | 0.63 | 87% | 30 |
| single agent + RAG + IWF critic | 60 | 4.33 | 4.45 | 4.47 | 80% | 0.30 | 98% | 48 |
| multi-agent + IWF critic | 60 | 4.56 | 4.73 | 4.78 | 88% | 0.18 | 98% | 94 |

| Difference (95% CI) | mean | grounded | correct answer | flaws / question |
|---|---|---|---|---|
| single agent + RAG + IWF critic − single agent + RAG | -0.10 [-0.36, +0.16] | -0.17 [-0.58, +0.25] | -0.12 [-0.53, +0.30] | **-0.33 [-0.57, -0.12]** |
| multi-agent + IWF critic − single agent + RAG + IWF critic | **+0.23 [+0.01, +0.47]** | +0.28 [-0.10, +0.70] | +0.32 [-0.03, +0.68] | -0.12 [-0.28, +0.05] |

### 3. Final run: four systems on one blueprint (2 runs × 30 questions)

Bold = best in column.

| System | n | mean | grounded | correct answer | clarity | distractors | Bloom match | pass rate | LLM calls / run |
|---|---|---|---|---|---|---|---|---|---|
| multi-agent (ours) | 60 | 4.52 | **4.75** | **4.78** | 4.45 | 3.90 | 4.72 | 87% | 68-72 |
| multi-agent + IWF critic | 60 | **4.56** | 4.73 | **4.78** | **4.58** | **3.97** | **4.73** | **88%** | 92-95 |
| single agent + RAG | 60 | 4.43 | 4.62 | 4.58 | 4.40 | 3.82 | **4.73** | 85% | 30 |
| single agent, no RAG | 60 | 4.28 | 4.38 | 4.53 | 4.37 | 3.70 | 4.43 | 73% | 1 |

<p align="center"><img src="docs/img/scores.png" width="820" alt="Scores per criterion and system with 95% CIs"></p>

Differences in the final run:

| Comparison | mean | grounded | correct answer | distractors |
|---|---|---|---|---|
| multi-agent (ours) − single agent + RAG | +0.09 [-0.12, +0.31] | +0.13 [-0.20, +0.48] | +0.20 [-0.13, +0.55] | +0.08 [-0.13, +0.30] |
| multi-agent (ours) − single agent, no RAG | **+0.24 [+0.01, +0.46]** | +0.37 [-0.02, +0.75] | +0.25 [-0.08, +0.58] | +0.20 [-0.02, +0.40] |
| multi-agent + IWF critic − single agent + RAG | +0.13 [-0.06, +0.33] | +0.12 [-0.23, +0.48] | +0.20 [-0.13, +0.55] | +0.15 [-0.03, +0.35] |
| multi-agent + IWF critic − single agent, no RAG | **+0.28 [+0.07, +0.49]** | +0.35 [-0.03, +0.73] | +0.25 [-0.08, +0.58] | **+0.27 [+0.08, +0.45]** |
| multi-agent + IWF critic − multi-agent (ours) | +0.04 [-0.13, +0.23] | -0.02 [-0.32, +0.28] | +0.00 [-0.28, +0.28] | +0.07 [-0.13, +0.28] |
| single agent + RAG − single agent, no RAG | +0.15 [-0.10, +0.39] | +0.23 [-0.17, +0.65] | +0.05 [-0.33, +0.43] | +0.12 [-0.08, +0.32] |

### 4. Pairwise: which question is better for the same slot?

The evaluator compares two systems' questions for the same blueprint slot, twice with the order swapped; a win needs both orders (runs: final1 + final2).

| A | B | slots | A wins | ties | B wins | net (95% CI) |
|---|---|---|---|---|---|---|
| multi-agent + IWF critic | single agent + RAG | 58 | 11 | 41 | 6 | +0.09 [-0.05, +0.22] |
| multi-agent + IWF critic | multi-agent (ours) | 56 | 10 | 36 | 10 | +0.00 [-0.16, +0.16] |
| single agent + RAG | multi-agent (ours) | 56 | 8 | 40 | 8 | +0.00 [-0.14, +0.14] |

<p align="center"><img src="docs/img/pairwise.png" width="760" alt="Pairwise wins, ties and losses"></p>

### 5. Item-writing flaws in the final run (rule-based, no LLM)

| System | flaws / question | acceptable (<2 flaws) | absolute words | longest = correct | stem word repeated |
|---|---|---|---|---|---|
| multi-agent (ours) | 0.53 | 92% | 15% | 3% | 23% |
| multi-agent + IWF critic | 0.18 | 98% | 2% | 3% | 2% |
| single agent + RAG | 0.63 | 87% | 13% | 3% | 33% |
| single agent, no RAG | 0.60 | 82% | 15% | 23% | 20% |

Mean flaws, multi-agent + critic − multi-agent: -0.35 [-0.55, -0.15]; − single+RAG: -0.45 [-0.67, -0.23]; − no-RAG: -0.42 [-0.67, -0.17].

<p align="center"><img src="docs/img/iwf.png" width="820" alt="Share of questions with each flaw"></p>

### 5b. Can a test-wise student guess without reading the question?

Accuracy of answering from the look of the options alone, on the final runs (chance = 25%, 95% CI; ties share the credit). The models put the correct answer mostly in A or B, so **every question is now shuffled after it is written** (deterministic per question; numeric options sorted ascending). The 'after shuffling' column applies that shuffle to the same questions; the results above were produced before this fix.

| System | correct letter A/B/C/D | always the most common letter | same letter after shuffling | always the longest option | always the most-shared-words option |
|---|---|---|---|---|---|
| multi-agent (ours) | 21/28/11/0 | 47% [35, 60] (B) | 33% [22, 45] | 29% [18, 40] | 37% [30, 44] |
| multi-agent + IWF critic | 19/30/10/1 | 50% [37, 63] (B) | 23% [13, 35] | 28% [18, 39] | 34% [27, 41] |
| single agent + RAG | 25/30/5/0 | 50% [38, 63] (B) | 15% [7, 25] | 22% [13, 33] | 33% [25, 40] |
| single agent, no RAG | 1/46/13/0 | 77% [65, 87] (B) | 35% [23, 47] | 49% [37, 61] | 26% [22, 31] |

<p align="center"><img src="docs/img/positions.png" width="760" alt="Position of the correct answer, as written and after shuffling"></p>

### Does the conclusion depend on the evaluator?

The same 240 questions re-scored by Gemma 4 26B:

| System | Qwen mean | Gemma mean | Gemma pass rate |
|---|---|---|---|
| multi-agent (ours) | 4.52 | 4.94 | 100% |
| multi-agent + IWF critic | 4.56 | 4.94 | 100% |
| single agent + RAG | 4.43 | 4.90 | 95% |
| single agent, no RAG | 4.28 | 4.78 | 93% |

| criterion | Spearman ρ | exact | within 1 point | mean (Qwen) | mean (Gemma) |
|---|---|---|---|---|---|
| grounded | 0.49 | 87% | 91% | 4.62 | 4.93 |
| correct_answer | 0.36 | 88% | 91% | 4.67 | 4.92 |
| clarity | 0.12 | 62% | 89% | 4.45 | 4.98 |
| distractor_quality | 0.31 | 32% | 91% | 3.85 | 4.62 |
| bloom_match | 0.26 | 75% | 94% | 4.65 | 4.98 |
| mean | 0.27 | 16% | 89% | 4.45 | 4.89 |

Pass/fail agreement 85%, Cohen's κ = 0.22.

<p align="center"><img src="docs/img/agreement.png" width="620" alt="Mean score per system by two evaluators"></p>

### Model swap: Qwen writes, Gemma evaluates (1 run)

Every agent uses Qwen3.8 27B and the evaluator is Gemma 4 26B, so the evaluator is again a different model family than the writer.

| System | delivered | mean (Gemma) | grounded | correct answer | distractors | pass rate | flaws / question | acceptable (<2 flaws) |
|---|---|---|---|---|---|---|---|---|
| multi-agent (ours) | 29 | 4.90 | 5.00 | 4.90 | 4.66 | 97% | 0.97 | 69% |
| multi-agent + IWF critic | 30 | 4.89 | 5.00 | 4.90 | 4.60 | 97% | 0.60 | 83% |
| single agent + RAG | 30 | 4.87 | 5.00 | 4.87 | 4.50 | 97% | 1.17 | 60% |
| single agent, no RAG | 30 | 4.81 | 4.87 | 4.90 | 4.53 | 97% | 1.63 | 50% |

Mean differences (95% CI): multi-agent (ours) - single agent + RAG: +0.02 [-0.09, +0.13]; multi-agent (ours) - single agent, no RAG: +0.08 [-0.05, +0.23]; multi-agent + IWF critic - single agent + RAG: +0.02 [-0.06, +0.11]; multi-agent + IWF critic - single agent, no RAG: +0.08 [-0.02, +0.21]; multi-agent + IWF critic - multi-agent (ours): +0.00 [-0.09, +0.11]; single agent + RAG - single agent, no RAG: +0.06 [-0.06, +0.20].

### 6. Revision rounds and run-to-run noise

Questions revised at least once: multi-agent 2, multi-agent + critic 20 (the critic sent back 24 judge-accepted attempts of 17 questions). 

<p align="center"><img src="docs/img/rounds.png" width="640" alt="Attempts and flaws per revision round"> <img src="docs/img/runs.png" width="560" alt="Mean score per run"></p>

Run-to-run differences of a system are as large as the differences between the systems with RAG, which is why every number above pools runs and comes with a confidence interval.


## Examples

Real questions, copied verbatim from the result files ([all six examples](results/final/examples.md)).

<details open>
<summary><b>1. The critic removes two give-aways (longest option, words from the stem)</b></summary>

System: **multi-agent + IWF critic** · run `final1` · id `ff334be9` · topic: 2D Transformations & Line Equations · Bloom: analyze

**Attempt 1** (revision 0) — judge mean 5.0, sent back; options the judge found correct: C (marked C); rule-based flaws: longest_option_correct, word_repeat, convergence; critic fired

> If a transformation is applied to a set of parallel lines such that they no longer remain parallel and instead intersect at a specific vanishing point, which of the following best describes the nature of this transformation?
>
> A. It is an affine transformation because it is not angle-preserving.
> B. It is a similarity transformation due to the presence of scaling parameters.
> C. It is a projective transformation because it contains the three specific parameters that allow parallel lines to intersect. ✔
> D. It is a rigid body transformation because it preserves the distance between points.

Feedback: Item-writing flaws to fix (keep the same correct answer and evidence):
- The correct option is much longer than the others; shorten it or make the distractors equally detailed so length does not give the answer away.
- The word(s) intersect, lines, parallel, specific appear in the stem and only in the correct option, which gives the answer away; rephrase the correct option or use them in distractors too.

**Attempt 2** (revision 1) — judge mean 5.0, sent back; options the judge found correct: C (marked C); rule-based flaws: word_repeat, convergence; critic fired

> If a transformation is applied to a set of parallel lines such that they no longer remain parallel and instead intersect at a specific vanishing point, which of the following best describes the nature of this transformation?
>
> A. It is an affine transformation because it is not angle-preserving.
> B. It is a similarity transformation due to the presence of scaling parameters.
> C. It is a projective transformation because of its three specific parameters. ✔
> D. It is a rigid body transformation because it preserves the distance between points.

Feedback: Item-writing flaws to fix (keep the same correct answer and evidence):
- The word(s) specific appear in the stem and only in the correct option, which gives the answer away; rephrase the correct option or use them in distractors too.

**Attempt 3** (revision 2) — judge mean 5.0, passed; options the judge found correct: C (marked C); rule-based flaws: convergence

> If a transformation is applied to a set of parallel lines such that they no longer remain parallel and instead intersect at a vanishing point, which of the following best describes the nature of this transformation?
>
> A. It is an affine transformation because it is not angle-preserving.
> B. It is a similarity transformation due to the presence of scaling parameters.
> C. It is a projective transformation because of its three additional parameters. ✔
> D. It is a rigid body transformation because it preserves the distance between points.

Feedback: none

Final marked answer: **C**. Explanation: A projective transformation is characterized by the fact that parallel lines may not stay parallel; this behavior is caused by the 3 parameters that constitute the 'projective part' of the transformation (2- Homogeneous Coordinates, p.31). An affine transformation preserves parallelism even if it is not angle-preserving (2- Homogeneous Coordinates, p.30). A similarity transformation includes scaling but still maintains properties like angle preservation or parallel line preservation depending on context, but specifically, it is the projective part that leads to the loss of parallelism (2- Homogeneous Coordinates, p.30, p.31). A rigid body transformation only involves translation and rotation, which does not account for the convergence of parallel lines at a vanishing point (2- Homogeneous Coordinates, p.29).

Frozen evaluator (Qwen): mean 4.6, grounded 5, correct_answer 5, clarity 4, distractor_quality 4, bloom_match 5, passed. Rule-based flaws of the final version: convergence.

</details>

<details>
<summary><b>2. The critic removes a clang clue: 'row' in the stem, 'row vector' in the answer</b></summary>

System: **multi-agent + IWF critic** · run `final1` · id `a1823923` · topic: Jacobian Matrices & Differential Motion · Bloom: apply

**Attempt 1** (revision 0) — judge mean 4.8, sent back; options the judge found correct: B (marked B); rule-based flaws: word_repeat; critic fired

> A robotic manipulator has its end effector position defined by the functions $x = f_1(q_1, \text{...}, q_n)$ and $y = f_2(q_1, \text{...}, q_n)$. If you are calculating the differential change in the vertical position $\delta y$ using a Jacobian matrix approach, which of the following correctly represents the structure of the row in the Jacobian matrix corresponding to the $y$ component?
>
> A. A column vector containing the partial derivatives $\frac{\partial y}{\partial q_1}, \dots, \frac{\partial y}{\partial q_n}$
> B. A row vector containing the partial derivatives $\frac{\partial y}{\partial q_1}, \dots, \frac{\partial y}{\partial q_n}$ ✔
> C. A scalar value representing the sum of all partial derivatives $\sum \frac{\partial y}{\partial q_i}$
> D. A single derivative component $\frac{\partial y}{\partial q_i}$ for a specific joint $i$

Feedback: Item-writing flaws to fix (keep the same correct answer and evidence):
- The word(s) row appear in the stem and only in the correct option, which gives the answer away; rephrase the correct option or use them in distractors too.

**Attempt 2** (revision 1) — judge mean 4.8, passed; options the judge found correct: B (marked B); rule-based flaws: none

> A robotic manipulator has its end effector position defined by the functions $x = f_1(q_1, \text{...}, q_n)$ and $y = f_2(q_1, \text{...}, q_n)$. If you are calculating the differential change in the vertical position $\delta y$ using a Jacobian matrix approach, which of the following correctly represents the structure of the partial derivatives for the $y$ component?
>
> A. A column vector containing the partial derivatives $\frac{\partial y}{\partial q_1}, \dots, \frac{\partial y}{\partial q_n}$
> B. A row vector containing the partial derivatives $\frac{\partial y}{\partial q_1}, \dots, \frac{\partial y}{\partial q_n}$ ✔
> C. A scalar value representing the sum of all partial derivatives $\sum \frac{\partial y}{\partial q_i}$
> D. A single derivative component $\frac{\partial y}{\partial q_i}$ for a specific joint $i$

Feedback: none

Final marked answer: **B**. Explanation: The Jacobian matrix relates variations in generalized coordinates $\delta q$ to variations in the output vector $\delta x$. For any component of the output (such as $y$), the corresponding row in the Jacobian matrix is a row vector composed of the partial derivatives of that component with respect to each generalized coordinate: $J_v = [\frac{\partial x_P}{\partial q_1} \dots \frac{\partial x_P}{\partial q_n}]$ (Lecture-Slides (1), p.234). Therefore, the entry for $\delta y$ is a row vector of its partial derivatives with respect to all $q_i$. The other options are incorrect because the Jacobian component for a single output dimension is not a column vector (which would imply a different dimensionality for $\delta x$), not a simple sum, and not limited to just one specific joint.

Frozen evaluator (Qwen): mean 4.6, grounded 5, correct_answer 5, clarity 4, distractor_quality 4, bloom_match 5, passed. Rule-based flaws of the final version: none.

</details>

<details>
<summary><b>3. The critic's fix creates a second correct answer; the judge catches it</b></summary>

System: **multi-agent + IWF critic** · run `final1` · id `c4b64e00` · topic: Camera Calibration & Mapping · Bloom: understand

**Attempt 1** (revision 0) — judge mean 5.0, sent back; options the judge found correct: B (marked B); rule-based flaws: absolute_terms; critic fired

> In the context of camera calibration matrices, which of the following best describes the relationship between a camera's intrinsic parameters and its classification?
>
> A. A camera is considered uncalibrated if its intrinsic parameters are known but do not change.
> B. A camera is considered metric if its intrinsic parameters are known and remain constant. ✔
> C. The process of camera calibration is specifically used to determine only the extrinsic parameters.
> D. An ideal camera model is characterized by having more parameters than a Euclidean camera model.

Feedback: Item-writing flaws to fix (keep the same correct answer and evidence):
- Remove absolute words (only) from the options; a test-wise student rules such options out.

**Attempt 2** (revision 1) — judge mean 4.0, sent back; options the judge found correct: AB (marked B); rule-based flaws: none

> In the context of camera calibration matrices, which of the following best describes the relationship between a camera's intrinsic parameters and its classification?
>
> A. A camera is considered uncalibrated if its intrinsic parameters are unknown
> B. A camera is considered metric if its intrinsic parameters are known and remain constant ✔
> C. The process of camera calibration is used to determine the extrinsic parameters
> D. An ideal camera model is characterized by having more parameters than a Euclidean camera model

Feedback: Options judged true from the evidence: ['A', 'B'], but exactly one (the marked B) must be true. A: The evidence states 'If the intrinsics are unknown, we call the camera uncalibrated'. The question has two correct options (A and B) based on the provided evidence. Both 'uncalibrated' (intrinsics unknown) and 'metric' (intrinsics known and constant) are explicitly defined in the text. To fix this, you should rephrase option A to be clearly false (e.g., 'A camera is considered calibrated if its intrinsic parameters are unknown') so that B is the only correct answer.

**Attempt 3** (revision 2) — judge mean 5.0, passed; options the judge found correct: B (marked B); rule-based flaws: none

> In the context of camera calibration matrices, which of the following best describes the relationship between a camera's intrinsic parameters and its classification?
>
> A. A camera is considered calibrated if its intrinsic parameters are unknown
> B. A camera is considered metric if its intrinsic parameters are known and remain constant ✔
> C. The process of camera calibration is used to determine the extrinsic parameters
> D. An ideal camera model is characterized by having more parameters than a Euclidean camera model

Feedback: none

Final marked answer: **B**. Explanation: A camera is called metric if its intrinsics are known and do not change (3- Camera Parameters Extrinsics and Intrinsic, p.70). The other options are incorrect because: a camera is considered calibrated if the intrinsics are known, whereas it is uncalibrated if they are unknown (3- Camera Parameters Extrinsics and Intrinsic, p.70); the process of camera calibration is specifically the process of obtaining the intrinsics (3- Camera Parameters Extrinsics and Intrinsic, p.70); and an ideal camera model has 7 parameters, whereas a Euclidean camera model has 9 parameters (3- Camera Parameters Extrinsics and Intrinsic, p.69).

Frozen evaluator (Qwen): mean 4.4, grounded 5, correct_answer 5, clarity 3, distractor_quality 4, bloom_match 5, passed. Rule-based flaws of the final version: none.

</details>

<details>
<summary><b>4. The judge catches a double answer twice; the reviser fixes it on the last try</b></summary>

System: **multi-agent + IWF critic** · run `final1` · id `af9f757b` · topic: Points and Lines at Infinity · Bloom: understand

**Attempt 1** (revision 0) — judge mean 4.2, sent back; options the judge found correct: AB (marked B); rule-based flaws: absolute_terms

> In the context of projective geometry and homogeneous coordinates, what is true regarding parallel lines?
>
> A. Parallel lines have no intersection point in the Euclidean plane.
> B. All parallel lines meet at a single point at infinity. ✔
> C. Every pair of parallel lines intersects at a unique vanishing point that depends on the line's position.
> D. Parallel lines can only be represented using infinite coordinates.

Feedback: Options judged true from the evidence: ['A', 'B'], but exactly one (the marked B) must be true. A: This is a true statement in Euclidean geometry, but it does not address the context of projective geometry requested by the stem. None. The question is well-constructed and directly tests the core concept of the provided material.

**Attempt 2** (revision 1) — judge mean 4.2, sent back; options the judge found correct: BD (marked B); rule-based flaws: absolute_terms

> In the context of projective geometry and homogeneous coordinates, which of the following is true regarding parallel lines?
>
> A. Parallel lines can only be represented using infinite coordinates.
> B. All parallel lines meet at a single point at infinity. ✔
> C. Every pair of parallel lines intersects at a unique vanishing point that depends on the line's position.
> D. In Euclidean geometry, parallel lines have no intersection point.

Feedback: Options judged true from the evidence: ['B', 'D'], but exactly one (the marked B) must be true. D: This is a true statement about Euclidean geometry, but it does not describe the behavior within projective geometry as requested by the stem context. The question is well-constructed. Option D is a 'distractor' that is technically true in Euclidean geometry but irrelevant to the specific context of projective geometry requested in the stem, which makes it a good test of reading comprehension/contextual application. One minor note: Option C could be slightly more ambiguous as 'vanishing point' is often used synonymously with 'point at infinity', but B is the most direct and explicitly supported answer.

**Attempt 3** (revision 2) — judge mean 4.8, passed; options the judge found correct: C (marked C); rule-based flaws: absolute_terms

> In the context of projective geometry and homogeneous coordinates, which of the following is true regarding parallel lines?
>
> A. Parallel lines can only be represented using infinite coordinates.
> B. Every direction has exactly one vanishing point that depends on the line's position.
> C. All parallel lines meet at a single point at infinity. ✔
> D. In Euclidean geometry, parallel lines have no intersection point.

Feedback: The question is well-constructed. Option D is a 'distractor' that is technically true in Euclidean geometry but does not address the projective geometry context requested, which is a good way to test if students understand the shift in paradigm. The explanation is thorough and uses the evidence correctly.

Final marked answer: **C**. Explanation: In projective geometry, all parallel lines meet at one point at infinity (2- Homogeneous Coordinates, p.57; 2- Homogeneous Coordinates, p.58). While it is true that parallel lines have no intersection in the Euclidean plane, this is a property of Euclidean geometry and does not describe the specific behavior within the context of projective geometry requested. Furthermore, while every direction has exactly one vanishing point (2- Homogeneous Coordinates, p.9), the vanishing point is defined as the 'point at infinity' for those parallel lines, rather than being dependent on the line's position within that direction. Finally, points at infinity can be explicitly modeled using finite coordinates (2- Homogeneous Coordinates, p.11; 2- Homogeneous Coordinates, p.55).

Frozen evaluator (Qwen): mean 4.8, grounded 5, correct_answer 5, clarity 5, distractor_quality 4, bloom_match 5, passed. Rule-based flaws of the final version: absolute_terms.

</details>

<details>
<summary><b>5. A good question accepted on the first try</b></summary>

System: **multi-agent + IWF critic** · run `final1` · id `33e867d6` · topic: Homogeneous Coordinates Conversion · Bloom: analyze

> Given a point represented by the homogeneous 4D vector $\mathbf{X} = [6, 12, 18, 3]^T$, which of the following correctly describes its transformation into Euclidean space?
>
> A. The resulting 3D Euclidean vector is $[2, 4, 6]^T$. ✔
> B. The resulting 3D Euclidean vector is $[6/3, 12/3, 18/3, 1]^T$.
> C. The resulting 3D Euclidean vector is $[6, 12, 18]^T$.
> D. The resulting 3D Euclidean vector is $[2, 4, 6, 1]^T$.

In-loop judge: mean 5.0, correct options found: A; rule-based flaws: none

Final marked answer: **A**. Explanation: To transform a 4-element homogeneous vector $\mathbf{X} = [U, V, W, T]^T$ into its corresponding 3D Euclidean vector, one must divide the first three components by the fourth component ($T$) to produce a 3-element vector $[U/T, V/T, W/T]^T$. In this case, dividing $6, 12,$ and $18$ by $3$ yields $[2, 4, 6]^T$. The option representing the normalized homogeneous vector $[6/3, 12/3, 18/3, 1]^T$ is still in a 4-dimensional homogeneous form, not the final Euclidean space. The option $[6, 12, 18]^T$ fails to perform the necessary division by $T$, and $[2, 4, 6, 1]^T$ remains a 4-dimensional vector.

Frozen evaluator (Qwen): mean 5.0, grounded 5, correct_answer 5, clarity 5, distractor_quality 5, bloom_match 5, passed. Rule-based flaws of the final version: none.

</details>

<details>
<summary><b>6. No-RAG baseline: the longest option is the answer, and the question is not grounded</b></summary>

System: **single agent, no RAG** · run `final1` · id `fb349932` · topic: 2D Transformations & Line Equations · Bloom: analyze

> In the context of 2D transformations, what is the effect of 'shear' on a geometric shape?
>
> A. It changes the scale of the object uniformly
> B. It compensates for digital camera sensor alignment
> C. It distorts the shape by shifting points proportional to their distance from an axis ✔
> D. It rotates the object around the origin

Final marked answer: **C**. Explanation: Shear compensation is mentioned in the context of calibration matrices, implying shear is a transformation that affects coordinates based on position.

Frozen evaluator (Qwen): mean 3.0, grounded 1, correct_answer 2, clarity 5, distractor_quality 4, bloom_match 3, failed. Rule-based flaws of the final version: longest_option_correct, word_repeat.

</details>


## What went wrong on the way

Every small test run found a real bug. The full log is in [docs/EXPERIMENTS.md](docs/EXPERIMENTS.md) and
[docs/LESSONS.md](docs/LESSONS.md); the highlights:

| Problem | What we saw | Fix |
|---|---|---|
| Uncontrolled difficulty | The one-call baseline picked its own Bloom levels, wrote only recall questions and scored highest (4.72 vs 4.44) | Shared blueprint for every system; score against the requested level |
| A judge that did nothing | The in-loop judge accepted 30/30, including "which transform keeps parallel lines parallel? → affine" (rigid and similarity also do) | Judge checks every option on its own; more than one correct option fails |
| Parsing meaning from free text | Option checks keyed by a free-text field: "as the …" was read as option A. A whole run (exp30b) was invalid | Fixed A-D keys and enum verdicts, enforced by structured output |
| "Every option is a true sentence" | The judge marked all four options true because each was a true fact from the slides | Ask whether the option *answers the question*, not whether it is true |
| A moving ruler | The judge and the evaluator shared one prompt, so improving the judge changed the scores of old runs | A separate frozen evaluator prompt and a `rescore` command to pool runs |
| Ceiling effect | Scores cluster at 4.5-5 out of 5 | Pairwise comparison, rule-based flaw counts, a blind human-rating form |
| False alarms in a new metric | "Duplicate options" flagged [4,8] vs [8,4] and "1 unit" vs "2 units": 15/15 false | Exact matches only; hand-check every new automatic metric |
| A critic that deleted correct content | "all/every/must" were flagged as absolute words, but are part of correct definitions | Removed from the rule after reading the traces |
| Hidden "thinking" | Gemma's reasoning used the whole token budget: 80/81 empty vision descriptions, a request stuck >10 min | Thinking off, output cap, short timeout, no silent retries |
| JSON breakage | The model copied the JSON schema back; LaTeX `\text` became TAB+"ext" | Server-side structured output, filled-in example, escape repair |
| The answer was almost always A or B | AI-written exams give the answer away by its position: on the final questions D was almost never correct, so always answering B scored about 50% | Options are shuffled after every question is written (deterministic, numbers ascending), and a "test-wise student" check is part of the results |
| A dropped tunnel killed a run | The SSH tunnel to the GPU dropped twice on 18 Dec; the first time every remaining call of the second final run failed and the run was lost | The LLM client now waits for the server (refused, reset *or* hung connection, checked by a health probe) and resends the same request; finished stages are skipped on restart |

## Limitations

- **One course, one language** (Principles of Robot Design, English slides). Other courses or Persian slides may behave differently.
- **LLM evaluators only.** A blind human-rating form (30 questions, 10 per system) is made by `scripts/human_eval.py`
  (kept out of git with its private answer key) but has not been filled in yet.
- **Rubric overlap.** The in-loop judge and the evaluator use similar criteria, so the multi-agent system is partly
  optimised toward what the evaluator measures.
- **Ceiling effect and sample size.** Even pooled over 4 runs, differences of ~0.1 on a 1-5 scale cannot be resolved.
- **Rule-based critic.** It only catches flaws a rule can see; that it lowers the rule-based flaw count is partly by construction.
- **Cost.** The multi-agent systems make 2-4× more LLM calls than single agent + RAG.
- **Second evaluator.** Gemma ranks the systems in nearly the same order as Qwen, but gives almost every question full
  marks, so per-question agreement is weak (see the agreement table); conclusions hold at the system level, not per question.
- **Shuffling came after the experiments.** All runs in this README were generated and scored with the biased answer
  positions; shuffling does not change a question's content, but its effect on the judge and the evaluator was not measured.
  The shared-words cue is not removed by shuffling.
- **Pooling runs that differ slightly.** Sections 1-2 pool earlier runs scored by the same frozen evaluator, whose system
  code was slightly older (earlier judge version; in abl1 the critic still flagged all/every/must).

## Quick start

```bash
pip install -e ".[dev,vision,eval,report]"
pytest -q                                   # offline tests with a scripted fake LLM

# put slide PDFs in data/slides/<course>/ (not committed); an Ollama server with the models in configs/
python -m exam_orchestra ingest     data/slides/robotics --out runs/robotics/chunks.json --vision
python -m exam_orchestra generate   runs/robotics/chunks.json --n 10 --out runs/demo
python -m exam_orchestra experiment runs/robotics/chunks.json --n 30 --with-critic --out runs/final1
python -m exam_orchestra pairwise   runs/robotics/chunks.json --runs runs/final1 runs/final2 --out runs/pairwise_final \
                                    --systems exam_multi_iwf exam_single_rag exam_multi
python -m exam_orchestra --config configs/eval_gemma.yaml rescore runs/robotics/chunks.json \
                                    --runs runs/final1 runs/final2 --out runs/rescore_gemma
```

Analysis without a GPU:

```bash
python scripts/bootstrap_ci.py      results/final/final_pooled_scores.json --metric grounded
python scripts/iwf_report.py        results/final/final1 results/final/final2
python scripts/evaluator_agreement.py results/final/final_pooled_scores.json results/final/rescore_gemma/rescore_scores.json
python scripts/rounds_report.py     results/final/final1/trace_multi_iwf.json
python scripts/make_report_assets.py   # every table and figure in this README and the report
python scripts/check_numbers.py        # verifies the README and the report against the result files
```

Each run writes `exam_*.json`, `exam_*.md` (readable), `exam_*.moodle.xml` (import into Moodle),
`trace_*.json` (every agent decision), `results.md/json` and `scores.json`.

## Project layout

```
exam_orchestra/
  config.py     settings from YAML (model + temperature per role)
  schemas.py    typed contracts between agents
  llm.py        OpenAI-compatible client, structured output, JSON repair, cost counters
  ingest.py     PDF -> clean text -> chunks;  vision.py  picture slides -> text
  retriever.py  BM25, dense and hybrid (RRF) retrieval behind one interface
  prompts.py    role prompts + the frozen evaluator and pairwise prompts
  agents.py     Planner, Generator, Judge, Reviser
  iwf.py        rule-based item-writing flaws + the IWF critic
  graph.py      LangGraph orchestrator (exam graph + per-question graph)
  baselines.py  single-agent baselines
  pairwise.py   order-swapped pairwise evaluation
  export.py     JSON / Markdown / Moodle XML
  cli.py        ingest / generate / experiment / ablation / rescore / pairwise
scripts/        bootstrap CIs, IWF report, evaluator agreement, revision rounds, human-eval form, report assets
docs/           EXPERIMENTS.md (every run), LESSONS.md (every problem), report_fa/ (full Persian report, PDF)
results/        tables, per-question scores, traces and logs of every reported run
```

A full write-up in Persian, with every problem we hit, the diagrams and the examples, is in
[`docs/report_fa/report.pdf`](docs/report_fa/report.pdf).

## License

MIT, see [LICENSE](LICENSE).

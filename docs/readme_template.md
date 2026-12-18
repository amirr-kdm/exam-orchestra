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

<!-- AUTO:tldr -->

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

<!-- AUTO:results -->

## Examples

Real questions, copied verbatim from the result files ([all six examples](results/final/examples.md)).

<!-- AUTO:examples -->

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

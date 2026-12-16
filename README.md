# exam-orchestra

An **orchestrated multi-agent system** that turns course slides into **grounded** multiple-choice exams.
Built with LangGraph, retrieval-augmented generation (RAG) and local open-weight LLMs (Gemma via Ollama).

> Status: working system, evaluated on one university course (Principles of Robot Design: 4 slide decks,
> 919 pages). Honest result: with a fair setup, the multi-agent system is **not measurably better** than a
> single agent with the same retrieval; see [Results](#results) and [what we learned](docs/LESSONS.md).

## Why

LLMs can write exam questions, but a single prompt produces questions that drift from the course,
repeat themselves, mark wrong answers as correct, and skip topics. Teachers then spend more time
checking than writing. exam-orchestra splits the job across specialised agents and an orchestrator
that controls quality and coverage, and every accepted question cites the slide it came from.

## Architecture

```
            ┌──────────── replan missing topics ────────────┐
            v                                               │
  slides → Planner ──(Send: one worker per question, in parallel)──→ Assemble → exam (JSON / Markdown / Moodle XML)
                         │
                         v
              Generator ──→ Judge ──pass──→ accepted
                 ▲  (RAG)     │ fail (≤ 2 rounds)
                 │            v
                 └──────── Reviser (RAG)
```

| Agent | Job | Sees |
|---|---|---|
| **Planner** (orchestrator) | Builds the exam blueprint: topics, number of questions, Bloom levels; replans for uncovered topics | Overview of all slides |
| **Generator** | Writes one question per task and cites evidence chunk ids | Chunks it retrieves for its topic |
| **Judge** | Checks every option ("does it answer the question?"), solves the question itself, then scores 5 rubric criteria (grounded, correct answer, clarity, distractors, Bloom match) and writes feedback. A second true option or a disagreement with the marked answer fails the question | **Only** the cited evidence, so unsupported answers fail |
| **Reviser** | Fixes rejected questions from the judge's feedback | Feedback + retrieved chunks |

Design choices:
- **Typed contracts** between agents (Pydantic), enforced by **server-side structured output**; enums and fixed
  keys instead of free text wherever code must read a decision.
- **Agents never call each other**; all control flow lives in the LangGraph graphs (`graph.py`).
- **Parallel workers** via LangGraph `Send` (map-reduce) with a list reducer for results.
- **Deterministic code where possible**: question counts (max 2 per topic), paraphrase-aware deduplication,
  evidence-id repair, citations (file + page range) and pass/fail rules are code, not prompts.
- **Hybrid retrieval**: BM25 + embeddings (embeddinggemma) fused with reciprocal rank fusion.
- **Full trace** of every question: each judge verdict per option, scores, feedback, revisions, errors.
- **Picture slides** (diagrams, formulas) are described once by a vision model and cached (`chunks.json`).
- Model-agnostic: every role's model and temperature is set in `configs/default.yaml`.

## Experiment

| System | What it removes |
|---|---|
| single agent, no RAG | one prompt writes the whole exam from a slide overview |
| single agent + RAG | same blueprint, grounded generator, but no judge, revision or replanning |
| multi-agent (ours) | full system |

**Fairness rule:** all three systems get the **same blueprint** (topics and Bloom levels) from the planner's
first round, and each question is scored against the level it was asked for. Without this, the simplest
baseline wrote only easy recall questions and "won" (see run 1 in [docs/EXPERIMENTS.md](docs/EXPERIMENTS.md)).

**Evaluator:** a different model family (Qwen3.8:27b) than the generator (Gemma 4 26B), with its own
**frozen** rubric prompt, so improving the in-loop judge never changes the ruler. `rescore` re-scores saved
exams from earlier runs with the frozen rubric so runs can be pooled.

## Results

Two independent runs of 30 questions per system, pooled (60 questions per system), all re-scored with the
frozen evaluator. Scores are 1-5; a question passes with mean >= 4, grounded >= 4 and correct answer >= 4.

| System | mean | grounded | correct answer | distractors | Bloom match | pass rate | LLM calls / 30 q |
|---|---|---|---|---|---|---|---|
| multi-agent (ours) | **4.60** | **4.92** | **4.80** | **3.97** | 4.77 | **93%** | 61-90 |
| single agent + RAG | 4.58 | 4.78 | 4.75 | 3.90 | **4.80** | 92% | 30 |
| single agent, no RAG | 4.50 | 4.67 | 4.77 | 3.77 | 4.63 | 88% | 1 |

Bootstrap 95% confidence intervals (10,000 resamples) of the difference in mean score:
multi vs single+RAG **+0.02 [-0.14, +0.19]**, multi vs no-RAG **+0.10 [-0.07, +0.28]**.
The only near-significant effect is grounding vs no-RAG (+0.25 [0.00, +0.53]), and that comes from retrieval,
which single+RAG also has.

**What this means**
- The multi-agent system is ahead on every pooled metric, but **no difference is statistically significant**,
  and the ranking flips between the two runs. Run-to-run noise is as large as the gap between systems.
- Scores sit near the ceiling (4.5-5), so an LLM evaluator cannot separate good from very good questions;
  distractor quality is the only criterion with room.
- What the orchestration demonstrably adds is visible in the traces, not the averages: controlled topic
  coverage (18 topics per 30 questions), wrong or double answers caught and revised before output, and an
  auditable evidence trail per question.
- Next steps: blind human evaluation of a sample, harder rubrics, more courses and more questions per system.

All tables, per-question scores and traces are in [`results/`](results/); the full log of runs, bugs and fixes
is in [docs/EXPERIMENTS.md](docs/EXPERIMENTS.md) and [docs/LESSONS.md](docs/LESSONS.md).

## Quick start

```bash
pip install -e ".[dev,vision]"
pytest -q                                   # offline tests with a scripted fake LLM

# put slide PDFs in data/slides/<course>/ (not committed)
python -m exam_orchestra ingest data/slides/robotics --out runs/robotics/chunks.json --vision
python -m exam_orchestra generate   runs/robotics/chunks.json --n 10 --out runs/robotics
python -m exam_orchestra experiment runs/robotics/chunks.json --n 30 --out runs/exp30
python -m exam_orchestra rescore    runs/robotics/chunks.json --runs runs/exp30 runs/exp30c --out runs/rescore1
```

Evaluation tools that need no LLM (`pip install -e ".[eval]"` for the Excel form):

```bash
python scripts/iwf_report.py runs/exp30 runs/exp30c --out results/iwf1     # rule-based item-writing flaws
python scripts/human_eval.py make  runs/exp30 runs/exp30c --per-system 10   # blind rating form + private key
python scripts/human_eval.py score human_eval/human_eval_key.json rater1.xlsx rater2.xlsx \
       --scores results/rescore1_rescore_scores.json --out results/human1
```

Outputs per run: `exam_*.json`, `exam_*.md` (human-readable), `exam_*.moodle.xml` (import into Moodle),
`trace_multi.json` (every judge verdict), `results.md`, `results.json`, `scores.json`.

## Project layout

```
exam_orchestra/
  config.py     settings from YAML
  schemas.py    typed contracts between agents
  llm.py        OpenAI-compatible client, JSON validation + retry, cost counters
  ingest.py     PDF -> clean text -> chunks (boilerplate and formula-debris removal)
  vision.py     describe picture-only slides with a vision LLM
  retriever.py  BM25, dense and hybrid (RRF) retrieval behind one interface
  prompts.py    role prompts
  agents.py     Planner, Generator, Judge, Reviser
  graph.py      LangGraph orchestrator (outer exam graph + inner per-question graph)
  baselines.py  single-agent baselines
  export.py     JSON / Markdown / Moodle XML
  cli.py        ingest / generate / experiment / rescore
docs/
  EXPERIMENTS.md  every run, its numbers and what changed after it
  LESSONS.md      challenges and lessons (evaluation, LLM engineering, RAG, infrastructure)
results/          tables, per-question scores and traces of the runs reported above
```

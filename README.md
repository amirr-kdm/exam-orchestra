# exam-orchestra

An **orchestrated multi-agent system** that turns course slides into **grounded** multiple-choice exams.
Built with LangGraph, retrieval-augmented generation (RAG) and local open-weight LLMs (Gemma via Ollama).

> Status: work in progress. Results table below will be filled from the first GPU run.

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
| **Judge** | Scores 5 rubric criteria (grounded, correct answer, clarity, distractors, Bloom match) and writes feedback | **Only** the cited evidence, so unsupported answers fail |
| **Reviser** | Fixes rejected questions from the judge's feedback | Feedback + retrieved chunks |

Design choices:
- **Typed contracts** between agents (Pydantic). LLM output is validated and retried on bad JSON.
- **Agents never call each other**; all control flow lives in the LangGraph graphs (`graph.py`).
- **Parallel workers** via LangGraph `Send` (map-reduce) with a list reducer for results.
- **Deterministic code where possible**: question counts, deduplication, ids and pass/fail rules are code, not prompts.
- **Picture slides** (diagrams, formulas) are described once by a vision model and cached (`chunks.json`).
- Model-agnostic: every role's model and temperature is set in `configs/default.yaml`.

## Experiment

| System | What it removes |
|---|---|
| single agent, no RAG | one prompt writes the whole exam from a slide overview |
| single agent + RAG | same blueprint, grounded generator, but no judge, revision or replanning |
| multi-agent (ours) | full system |

All final exams are scored by the same evaluator, and we report rubric scores, pass rate,
topic coverage and cost (LLM calls, tokens, seconds). A human evaluation of a sample is planned.

Results: _pending first run_.

## Quick start

```bash
pip install -e ".[dev,vision]"
pytest -q                                   # offline tests with a scripted fake LLM

# put slide PDFs in data/slides/<course>/ (not committed)
python -m exam_orchestra ingest data/slides/robotics --out runs/robotics/chunks.json --vision
python -m exam_orchestra generate   runs/robotics/chunks.json --n 10 --out runs/robotics
python -m exam_orchestra experiment runs/robotics/chunks.json --n 15 --out runs/robotics
```

Outputs per run: `exam_*.json`, `exam_*.md` (human-readable), `exam_*.moodle.xml` (import into Moodle),
`results.md`, `results.json`.

## Project layout

```
exam_orchestra/
  config.py     settings from YAML
  schemas.py    typed contracts between agents
  llm.py        OpenAI-compatible client, JSON validation + retry, cost counters
  ingest.py     PDF -> clean text -> chunks (boilerplate and formula-debris removal)
  vision.py     describe picture-only slides with a vision LLM
  retriever.py  BM25 and dense retrieval behind one interface
  prompts.py    role prompts
  agents.py     Planner, Generator, Judge, Reviser
  graph.py      LangGraph orchestrator (outer exam graph + inner per-question graph)
  baselines.py  single-agent baselines
  export.py     JSON / Markdown / Moodle XML
  cli.py        ingest / generate / experiment
```

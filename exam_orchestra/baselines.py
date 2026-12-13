"""Baselines for the experiment. Each one removes a piece of the multi-agent system,
so the results table shows what each piece contributes:

  single      one LLM call writes the whole exam from a material overview (no RAG, no judge)
  single_rag  same blueprint as the full system, one grounded Generator call per question, no judge
  multi       full orchestrated system: planner + parallel generators + judge/revise loop + replanning
"""
from __future__ import annotations

import uuid

from pydantic import BaseModel

from . import prompts
from .agents import Generator, overview
from .llm import LLM
from .schemas import Chunk, ExamBlueprint, Question


class _Draft(BaseModel):
    topic: str
    bloom: str
    stem: str
    options: list[str]
    answer_index: int
    explanation: str


class _Exam(BaseModel):
    questions: list[_Draft]


def single_agent(llm: LLM, chunks: list[Chunk], n: int, blueprint: ExamBlueprint | None = None) -> list[Question]:
    """With a blueprint, the baseline must write the same topics at the same Bloom levels as the
    other systems, so all three are compared on equally hard exams."""
    user = f"Course material:\n{overview(chunks, max_chars=12000)}\n\nWrite {n} questions."
    if blueprint is not None:
        rows = [f"- {t.topic} | {t.bloom_levels[i % len(t.bloom_levels)]}"
                for t in blueprint.topics for i in range(t.n_questions)]
        user += "\nBlueprint (topic | Bloom level), one question per line:\n" + "\n".join(rows)
    exam = llm.chat_json("generator", prompts.SINGLE_AGENT, user, _Exam,
                         max_tokens=600 * n + 500)  # one call writes the whole exam
    planned = ([(t.topic, t.bloom_levels[i % len(t.bloom_levels)]) for t in blueprint.topics
                for i in range(t.n_questions)] if blueprint is not None else [])
    out = []
    for k, d in enumerate(exam.questions[:n]):
        bloom = d.bloom if d.bloom in ("remember", "understand", "apply", "analyze") else "understand"
        if k < len(planned):  # judged against the level it was ASKED for, like the other systems
            bloom = planned[k][1]
        try:
            out.append(Question(id=uuid.uuid4().hex[:8], topic=d.topic, bloom=bloom, stem=d.stem,
                                options=d.options, answer_index=d.answer_index, explanation=d.explanation))
        except ValueError as e:  # malformed question (e.g. 3 options) counts as a lost question
            print(f"single agent: dropped question {k + 1} ({str(e).splitlines()[0][:120]})", flush=True)
    print(f"single agent: model wrote {len(exam.questions)} questions, {len(out)} valid, "
          f"reply cut by max_tokens: {llm.usage.truncated > 0}", flush=True)
    return out


def single_rag(gen: Generator, blueprint: ExamBlueprint) -> list[Question]:
    out: list[Question] = []
    for t in blueprint.topics:
        for i in range(t.n_questions):
            try:
                q, _ = gen.run(t.topic, t.bloom_levels[i % len(t.bloom_levels)], [x.stem for x in out])
                out.append(q)
            except Exception:
                continue
    return out

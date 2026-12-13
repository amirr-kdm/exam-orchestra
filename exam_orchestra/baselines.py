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


def single_agent(llm: LLM, chunks: list[Chunk], n: int) -> list[Question]:
    user = f"Course material:\n{overview(chunks, max_chars=12000)}\n\nWrite {n} questions."
    exam = llm.chat_json("generator", prompts.SINGLE_AGENT, user, _Exam,
                         max_tokens=600 * n + 500)  # one call writes the whole exam
    out = []
    for d in exam.questions[:n]:
        bloom = d.bloom if d.bloom in ("remember", "understand", "apply", "analyze") else "understand"
        try:
            out.append(Question(id=uuid.uuid4().hex[:8], topic=d.topic, bloom=bloom, stem=d.stem,
                                options=d.options, answer_index=d.answer_index, explanation=d.explanation))
        except ValueError:
            continue  # malformed question (e.g. 3 options) counts as a lost question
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

"""The four agents. Each one = a role prompt + typed input/output + the tools it may use.

They share one LLM client and one retriever, but never call each other directly:
the LangGraph orchestrator (graph.py) decides who runs next. This keeps every agent
small, testable on its own, and swappable.
"""
from __future__ import annotations

import difflib
import json
import re
import uuid
from typing import Literal

from pydantic import BaseModel, Field

from . import prompts
from .iwf import shuffle_options
from .llm import LLM
from .retriever import Retriever, format_context
from .schemas import Chunk, ExamBlueprint, Judgement, Question, RubricScores, TopicPlan


class _QuestionDraft(BaseModel):
    """What the model fills in; id/topic/bloom are set by code, not trusted to the model."""
    stem: str
    options: list[str] = Field(min_length=4, max_length=4)
    answer_index: int
    explanation: str
    evidence_chunk_ids: list[str]


def fix_evidence_ids(ids: list[str], ctx: list[Chunk]) -> list[str]:
    """Models sometimes mistype chunk ids (a dropped letter, extra spaces). Map each id to the
    closest id among the chunks it was actually shown; drop ids that match nothing."""
    shown = [c.id for c in ctx]
    out = []
    for i in ids:
        i = i.strip()
        hit = i if i in shown else next(iter(difflib.get_close_matches(i, shown, n=1, cutoff=0.8)), None)
        if hit and hit not in out:
            out.append(hit)
    return out or shown[:1]


def clean_explanation(text: str) -> str:
    """Safety net for what students see: drop chunk ids ("Slides#161" -> "Slides")
    and turn 1-based "Option 3" into "Option C" (options are shown as A-D)."""
    text = re.sub(r"#\d+", "", text)
    return re.sub(r"\b[Oo]ption (\d)\b", lambda m: f"Option {'ABCD'[int(m.group(1)) - 1]}"
                  if 1 <= int(m.group(1)) <= 4 else m.group(0), text)


class _Check(BaseModel):
    # an enum: structured output can only write these. "true" = this option correctly ANSWERS the question.
    verdict: Literal["true", "false", "unsupported"]
    reason: str = Field(description="one short sentence: does this option answer the question as asked?")


class _OptionChecks(BaseModel):
    # One fixed key per option. (A free-text "option" field broke: the model sometimes wrote the option's
    # text, and taking its first letter turned "as the ..." into "A".)
    A: _Check
    B: _Check
    C: _Check
    D: _Check


class _JudgeOut(BaseModel):
    # Field order matters: with structured output the model writes these in order, so it must check
    # EVERY option and SOLVE the question from the evidence before it is allowed to score it.
    option_checks: _OptionChecks
    solution: str = Field(description="2-4 sentences: solve the question using only the evidence")
    own_answer: Literal["A", "B", "C", "D"]
    scores: RubricScores
    feedback: str


def lettered(q: Question) -> dict:
    """How agents see a question: options as A-D and the marked answer as a letter (no 0-based index)."""
    return {"stem": q.stem, "options": {"ABCD"[i]: o for i, o in enumerate(q.options)},
            "marked_answer": "ABCD"[q.answer_index], "explanation": q.explanation, "bloom": q.bloom}


def overview(chunks: list[Chunk], max_chars: int = 8000, head_chars: int = 200) -> str:
    """A cheap overview for the planner that covers EVERY source file.

    The budget is split equally between files, and inside a file the chunks are sampled
    evenly from start to end. (Taking only the first chunks made the planner see just
    the first slide deck, so every question came from one file.)
    """
    by_source: dict[str, list[Chunk]] = {}
    for c in chunks:
        by_source.setdefault(c.source, []).append(c)
    if not by_source:
        return ""
    per_source = max(1, (max_chars // len(by_source)) // head_chars)
    lines = []
    for source, group in by_source.items():
        k = min(per_source, len(group))
        idx = sorted({round(i * (len(group) - 1) / max(k - 1, 1)) for i in range(k)})
        lines.append(f"## {source} ({len(group)} chunks)")
        for c in (group[j] for j in idx):
            head = c.text[:head_chars].replace("\n", " ")
            lines.append(f"- (p.{c.page}) {head}")
    return "\n".join(lines)


class Planner:
    """Orchestrator brain: reads the material and decides WHAT the exam should test."""
    role = "planner"

    def __init__(self, llm: LLM):
        self.llm = llm

    def run(self, chunks: list[Chunk], n_questions: int, missing: list[str] | None = None) -> ExamBlueprint:
        user = f"Course material overview:\n{overview(chunks)}\n\nNumber of questions: {n_questions}"
        if missing:
            user += f"\nThe previous exam left these topics under-covered, plan only for them: {missing}"
        bp = self.llm.chat_json(self.role, prompts.PLANNER, user, ExamBlueprint)
        return fix_total(bp, n_questions)


def fix_total(bp: ExamBlueprint, n: int, max_per_topic: int = 2) -> ExamBlueprint:
    """Models miscount. Force the blueprint to sum to exactly n questions, with at most
    max_per_topic per topic where possible (many questions on one topic came out as near-duplicates)."""
    topics = [t for t in bp.topics if t.n_questions > 0] or [TopicPlan(topic="general", n_questions=n, bloom_levels=["understand"])]
    if len(topics) * max_per_topic >= n:
        for t in topics:
            t.n_questions = min(t.n_questions, max_per_topic)
    total = sum(t.n_questions for t in topics)
    while total > n:
        biggest = max(topics, key=lambda t: t.n_questions)
        biggest.n_questions -= 1
        total -= 1
        topics = [t for t in topics if t.n_questions > 0]
    while total < n:  # top up the topics with the fewest questions first
        min(topics, key=lambda t: t.n_questions).n_questions += 1
        total += 1
    return ExamBlueprint(topics=topics)


class Generator:
    """Writes one question per task, grounded in chunks it retrieves itself (agentic RAG)."""
    role = "generator"

    def __init__(self, llm: LLM, retriever: Retriever, top_k: int = 4):
        self.llm, self.retriever, self.top_k = llm, retriever, top_k

    def run(self, topic: str, bloom: str, avoid: list[str] | None = None,
            part: tuple[int, int] | None = None) -> tuple[Question, list[Chunk]]:
        ctx = self.retriever.search(topic, self.top_k)
        user = f"Topic: {topic}\nBloom level: {bloom}\n\nChunks:\n{format_context(ctx)}"
        if part and part[1] > 1:
            # sibling questions on this topic are written in parallel and cannot see each other
            user += (f"\n\nThis is question {part[0]} of {part[1]} on this topic, written in parallel with the "
                     f"others. Test sub-point number {part[0]} of the topic (in the order the chunks present it), "
                     "not the same fact as the other questions.")
        if avoid:
            user += "\n\nDo not repeat these existing questions:\n" + "\n".join(f"- {s}" for s in avoid[-8:])
        d = self.llm.chat_json(self.role, prompts.GENERATOR, user, _QuestionDraft)
        q = Question(id=uuid.uuid4().hex[:8], topic=topic, bloom=bloom,
                     **{**d.model_dump(), "explanation": clean_explanation(d.explanation),
                        "evidence_chunk_ids": fix_evidence_ids(d.evidence_chunk_ids, ctx)})
        return shuffle_options(q), ctx  # the model's own answer position is biased toward A/B


class Judge:
    """Scores a question against a rubric, seeing ONLY the evidence chunks (grounding check)."""
    role = "judge"

    def __init__(self, llm: LLM, chunks_by_id: dict[str, Chunk], threshold: float = 4.0,
                 prompt: str = prompts.JUDGE):
        self.llm, self.chunks_by_id, self.threshold, self.prompt = llm, chunks_by_id, threshold, prompt

    def run(self, q: Question, fallback_ctx: list[Chunk]) -> Judgement:
        evidence = [self.chunks_by_id[i] for i in q.evidence_chunk_ids if i in self.chunks_by_id] or fallback_ctx
        user = (f"Question:\n{json.dumps(lettered(q), ensure_ascii=False, indent=1)}\n\n"
                f"Evidence chunks:\n{format_context(evidence)}")
        out = self.llm.chat_json(self.role, self.prompt, user, _JudgeOut)
        marked = "ABCD"[q.answer_index]
        checks = out.option_checks.model_dump()
        true_opts = [k for k in "ABCD" if checks[k]["verdict"] == "true"]
        if true_opts != [marked]:
            # exactly one option may be true, and it must be the marked one
            out.scores.correct_answer = min(out.scores.correct_answer, 2)
            why = "; ".join(f"{k}: {checks[k]['reason']}" for k in "ABCD" if k in set(true_opts) ^ {marked})
            out.feedback = (f"Options judged true from the evidence: {true_opts or 'none'}, but exactly one "
                            f"(the marked {marked}) must be true. {why} " + out.feedback)
        own = out.own_answer
        if own in "ABCD" and own and own != "ABCD"[q.answer_index]:
            # the judge solved it differently: the marked answer cannot count as correct
            out.scores.correct_answer = min(out.scores.correct_answer, 2)
            out.feedback = (f"Solving from the evidence gives {own}, not the marked "
                            f"{'ABCD'[q.answer_index]}: {out.solution} " + out.feedback)
        passed = out.scores.mean >= self.threshold and out.scores.grounded >= 4 and out.scores.correct_answer >= 4
        return Judgement(question_id=q.id, scores=out.scores, feedback=out.feedback, passed=passed,
                         own_answer=own, solution=out.solution, true_options="".join(true_opts),
                         option_checks=checks)


class Reviser:
    """Fixes a rejected question using the judge's feedback and the same evidence."""
    role = "reviser"

    def __init__(self, llm: LLM, retriever: Retriever, top_k: int = 4):
        self.llm, self.retriever, self.top_k = llm, retriever, top_k

    def run(self, q: Question, j: Judgement) -> Question:
        ctx = self.retriever.search(f"{q.topic} {q.stem}", self.top_k)
        user = (f"Question:\n{json.dumps(lettered(q), ensure_ascii=False, indent=1)}\n\n"
                f"Reviewer feedback:\n{j.feedback}\n\nChunks:\n{format_context(ctx)}")
        d = self.llm.chat_json(self.role, prompts.REVISER, user, _QuestionDraft)
        return shuffle_options(Question(id=q.id, topic=q.topic, bloom=q.bloom, revisions=q.revisions + 1,
                        **{**d.model_dump(), "explanation": clean_explanation(d.explanation),
                           "evidence_chunk_ids": fix_evidence_ids(d.evidence_chunk_ids, ctx)}))

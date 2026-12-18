"""Baselines for the experiment. Each one removes a piece of the multi-agent system,
so the results table shows what each piece contributes:

  single      one LLM call writes the whole exam from a material overview (no RAG, no judge)
  single_rag  same blueprint as the full system, one grounded Generator call per question, no judge
  single_rag_iwf  single_rag plus the rule-based IWF critic: a flagged question goes to the Reviser (no LLM judge)
  multi       full orchestrated system: planner + parallel generators + judge/revise loop + replanning
"""
from __future__ import annotations

import uuid

from pydantic import BaseModel

from . import iwf, prompts
from .agents import Generator, Reviser, overview
from .llm import LLM
from .schemas import Chunk, ExamBlueprint, Question, TopicPlan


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
            out.append(iwf.shuffle_options(Question(id=uuid.uuid4().hex[:8], topic=d.topic, bloom=bloom, stem=d.stem,
                                options=d.options, answer_index=d.answer_index, explanation=d.explanation)))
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


def blueprint_from_questions(qs: list[Question]) -> ExamBlueprint:
    """Rebuild the blueprint a run used from its single+RAG exam, which follows the blueprint slot by slot
    (consecutive questions on one topic = one blueprint line, Bloom levels in order)."""
    topics: list[TopicPlan] = []
    for q in qs:
        if topics and topics[-1].topic == q.topic:
            topics[-1].n_questions += 1
            topics[-1].bloom_levels.append(q.bloom)
        else:
            topics.append(TopicPlan(topic=q.topic, n_questions=1, bloom_levels=[q.bloom]))
    return ExamBlueprint(topics=topics)


class _Feedback:
    """The Reviser only reads .feedback from a judgement."""
    def __init__(self, feedback: str):
        self.feedback = feedback


def single_rag_iwf(gen: Generator, rev: Reviser, blueprint: ExamBlueprint,
                   max_revisions: int = 2) -> tuple[list[Question], list[dict]]:
    """single_rag + the rule-based critic, without the LLM judge: tests whether the critic's effect needs the
    multi-agent loop. Same fix instructions as in the multi-agent system (iwf.critique)."""
    out: list[Question] = []
    trace: list[dict] = []
    for t in blueprint.topics:
        for i in range(t.n_questions):
            attempts = []
            try:
                q, _ = gen.run(t.topic, t.bloom_levels[i % len(t.bloom_levels)], [x.stem for x in out])
                while True:
                    fixes = iwf.critique(q)
                    attempts.append({"revision": q.revisions, "iwf_flaws": [f for f, v in iwf.check(q).items() if v],
                                     "critic_fired": bool(fixes) and q.revisions < max_revisions,
                                     "stem": q.stem, "options": list(q.options), "marked_answer": "ABCD"[q.answer_index]})
                    if not fixes or q.revisions >= max_revisions:
                        break
                    q = rev.run(q, _Feedback("Item-writing flaws to fix (keep the same correct answer and evidence):\n- "
                                             + "\n- ".join(fixes)))
                out.append(q)
                trace.append({"topic": t.topic, "status": "accepted", "final_stem": q.stem, "attempts": attempts})
            except Exception as e:
                trace.append({"topic": t.topic, "status": "error", "error": str(e)[:300], "attempts": attempts})
    return out, trace

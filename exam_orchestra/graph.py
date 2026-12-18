"""The orchestrator: two LangGraph graphs wired together.

Outer graph (exam level)                 Inner graph (one question, runs in parallel)
  plan -> fan-out (Send) -> assemble        generate -> judge --pass--> done
            ^                  |                          |  fail, revisions < max
            +--- replan if ----+                          v
                 topics missing                         revise -> judge
                                                          fail, budget spent -> dropped

The orchestrator owns all control flow; agents only do their single job.
"""
from __future__ import annotations

import operator
from typing import Annotated, Literal, TypedDict

from langgraph.graph import END, START, StateGraph
from langgraph.types import Send

from . import iwf
from .agents import Generator, Judge, Planner, Reviser
from .schemas import Chunk, ExamBlueprint, Judgement, Question


# ---------- inner graph: the life of one question ----------
class QState(TypedDict, total=False):
    topic: str
    bloom: str
    avoid: list[str]
    part: tuple[int, int]        # (i, n): this is question i of n on the same topic
    question: Question
    context: list[Chunk]
    judgement: Judgement
    history: list[dict]          # every judge verdict, for the trace / analysis


def build_question_graph(gen: Generator, judge: Judge, rev: Reviser, max_revisions: int,
                         iwf_critic: bool = False):
    def generate(s: QState) -> QState:
        q, ctx = gen.run(s["topic"], s["bloom"], s.get("avoid"), s.get("part"))
        return {"question": q, "context": ctx, "history": []}

    def do_judge(s: QState) -> QState:
        q = s["question"]
        j = judge.run(q, s["context"])
        flaws = [f for f, v in iwf.check(q).items() if v]  # logged for every system: per-round analysis
        critic_fired = False
        if iwf_critic and j.passed and q.revisions < max_revisions:
            fixes = iwf.critique(q)
            if fixes:  # the judge accepted it, but the rule-based critic sends it back once more
                critic_fired = True
                j = j.model_copy(update={"passed": False, "feedback": "Item-writing flaws to fix (keep the "
                                         "same correct answer and evidence):\n- " + "\n- ".join(fixes)})
        rec = {"iwf_flaws": flaws, "critic_fired": critic_fired, "revision": s["question"].revisions, "mean": j.scores.mean, "passed": j.passed,
               "scores": j.scores.model_dump(), "feedback": j.feedback,
               "judge_answer": j.own_answer, "true_options": j.true_options, "option_checks": j.option_checks, "marked_answer": "ABCD"[s["question"].answer_index],
               "judge_solution": j.solution, "stem": s["question"].stem,
               "options": list(s["question"].options)}
        return {"judgement": j, "history": s.get("history", []) + [rec]}

    def revise(s: QState) -> QState:
        return {"question": rev.run(s["question"], s["judgement"])}

    def route(s: QState) -> Literal["revise", "__end__"]:
        if s["judgement"].passed or s["question"].revisions >= max_revisions:
            return END
        return "revise"

    g = StateGraph(QState)
    g.add_node("generate", generate)
    g.add_node("judge", do_judge)
    g.add_node("revise", revise)
    g.add_edge(START, "generate")
    g.add_edge("generate", "judge")
    g.add_conditional_edges("judge", route)
    g.add_edge("revise", "judge")
    return g.compile()


# ---------- outer graph: the whole exam ----------
class ExamState(TypedDict, total=False):
    n_questions: int
    blueprint: ExamBlueprint
    first_blueprint: ExamBlueprint   # round-1 plan, shared with the baselines for a fair comparison
    round: int
    # Annotated with operator.add = parallel workers append instead of overwrite (a reducer)
    results: Annotated[list[dict], operator.add]
    accepted: list[Question]
    missing: list[str]


def build_exam_graph(chunks: list[Chunk], planner: Planner, gen: Generator, judge: Judge, rev: Reviser,
                     max_revisions: int = 2, max_rounds: int = 2, iwf_critic: bool = False,
                     first_blueprint: ExamBlueprint | None = None):
    """iwf_critic: add the rule-based item-writing-flaw critic to the judge -> revise loop.
    first_blueprint: use this plan in round 1 instead of asking the planner (for a controlled comparison)."""
    qgraph = build_question_graph(gen, judge, rev, max_revisions, iwf_critic)

    def plan(s: ExamState) -> ExamState:
        n = s["n_questions"] - len(s.get("accepted", []))
        if first_blueprint is not None and "first_blueprint" not in s:
            bp = first_blueprint.model_copy(deep=True)
        else:
            bp = planner.run(chunks, n, missing=s.get("missing"))
        out = {"blueprint": bp, "round": s.get("round", 0) + 1}
        if "first_blueprint" not in s:
            out["first_blueprint"] = bp
        return out

    def fan_out(s: ExamState) -> list[Send]:
        """One Send per question = LangGraph runs the workers in parallel."""
        avoid = [q.stem for q in s.get("accepted", [])]
        sends = []
        for t in s["blueprint"].topics:
            for i in range(t.n_questions):
                bloom = t.bloom_levels[i % len(t.bloom_levels)]
                sends.append(Send("question_worker", {"topic": t.topic, "bloom": bloom, "avoid": avoid,
                                                       "part": (i + 1, t.n_questions)}))
        return sends

    def question_worker(s: QState) -> ExamState:
        try:
            out = qgraph.invoke(s)
            return {"results": [{"question": out["question"], "judgement": out["judgement"],
                                 "history": out["history"], "round": None}]}
        except Exception as e:  # one broken question must not kill the exam
            return {"results": [{"error": f"{type(e).__name__}: {e}"[:1000], "topic": s["topic"]}]}

    def assemble(s: ExamState) -> ExamState:
        accepted = list(s.get("accepted", []))
        for r in s.get("results", []):
            q, j = r.get("question"), r.get("judgement")
            if q and j and j.passed and not any(near_duplicate(q, a) for a in accepted):
                accepted.append(q)
        planned = [t.topic for t in s["blueprint"].topics]
        covered = {q.topic for q in accepted}
        missing = [t for t in planned if t not in covered]
        return {"accepted": accepted[: s["n_questions"]], "missing": missing}

    def after_assemble(s: ExamState) -> Literal["plan", "__end__"]:
        short = len(s["accepted"]) < s["n_questions"]
        return "plan" if short and s["round"] < max_rounds else END

    g = StateGraph(ExamState)
    g.add_node("plan", plan)
    g.add_node("question_worker", question_worker)
    g.add_node("assemble", assemble)
    g.add_edge(START, "plan")
    g.add_conditional_edges("plan", fan_out, ["question_worker"])
    g.add_edge("question_worker", "assemble")
    g.add_conditional_edges("assemble", after_assemble)
    return g.compile()


def normalize(text: str) -> str:
    return " ".join(text.lower().split())


def near_duplicate(a: Question, b: Question, threshold: float = 0.5) -> bool:
    """Same question reworded? Compare the (stemmed) words of stem + correct answer (Jaccard overlap).
    Exact-text matching missed paraphrased repeats like three '12 equations, 6 unknowns' questions."""
    from .retriever import tokenize

    def words(q: Question) -> set[str]:
        return set(tokenize(q.stem + " " + q.options[q.answer_index]))
    wa, wb = words(a), words(b)
    return bool(wa and wb) and len(wa & wb) / len(wa | wb) >= threshold

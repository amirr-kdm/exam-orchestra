"""Pairwise evaluation: which of two questions written for the SAME blueprint slot is better?

Absolute 1-5 scores saturate near 5 (ceiling effect), so small quality differences vanish. All systems
share the round-1 blueprint, so for every slot (topic, Bloom level, k-th question) each system has one
question. The frozen evaluator model compares them two at a time, twice with the order swapped to
cancel position bias: a system wins a slot only if it wins in both orders, otherwise it is a tie.
Output: per pair of systems, wins / ties / losses and a bootstrap 95% CI of (win rate - loss rate).
"""
from __future__ import annotations

import json
import random
from collections import defaultdict
from itertools import combinations
from pathlib import Path
from typing import Literal

from pydantic import BaseModel

from . import prompts
from .agents import format_context
from .llm import LLM
from .retriever import build_retriever
from .schemas import Question


class _PairOut(BaseModel):
    reason: str
    winner: Literal["1", "2", "tie"]


def shown(q: Question) -> dict:
    """What the comparer sees: no explanation or citations (the no-RAG baseline has none, it would be spotted)."""
    return {"stem": q.stem, "options": {"ABCD"[i]: o for i, o in enumerate(q.options)},
            "marked_answer": "ABCD"[q.answer_index]}


def slots(questions: list[Question]) -> dict[tuple, Question]:
    """(topic, bloom, k) -> question; k counts repeats of the same topic and level."""
    seen: dict[tuple, int] = defaultdict(int)
    out = {}
    for q in questions:
        key = (q.topic.strip().lower(), q.bloom)
        out[(*key, seen[key])] = q
        seen[key] += 1
    return out


def compare(llm: LLM, q1: Question, q2: Question, context: str) -> str:
    user = (f"Topic: {q1.topic}\nRequested Bloom level: {q1.bloom}\n\nCourse material excerpts:\n{context}\n\n"
            f"Question 1:\n{json.dumps(shown(q1), ensure_ascii=False, indent=1)}\n\n"
            f"Question 2:\n{json.dumps(shown(q2), ensure_ascii=False, indent=1)}")
    return llm.chat_json("pairwise", prompts.PAIRWISE, user, _PairOut).winner


def judge_pair(llm: LLM, a: Question, b: Question, context: str) -> str:
    """'a', 'b' or 'tie', from two comparisons with the order swapped."""
    first, second = compare(llm, a, b, context), compare(llm, b, a, context)
    if first == "1" and second == "2":
        return "a"
    if first == "2" and second == "1":
        return "b"
    return "tie"


def win_ci(outcomes: list[int], n: int = 10000, seed: int = 0) -> tuple[float, float, float]:
    """outcomes: +1 win, 0 tie, -1 loss. Returns mean (= win rate - loss rate) and a bootstrap 95% CI."""
    rng = random.Random(seed)
    m = sum(outcomes) / len(outcomes)
    d = sorted(sum(rng.choices(outcomes, k=len(outcomes))) / len(outcomes) for _ in range(n))
    return m, d[int(0.025 * n)], d[int(0.975 * n)]


def run_pairwise(s, chunks, runs: list[str], out: Path, systems: list[str]) -> dict:
    from .cli import SYSTEMS
    llm = LLM(s.llm)
    retr = build_retriever(chunks, s.embeddings.backend, llm.client, s.embeddings.model)
    out.mkdir(parents=True, exist_ok=True)
    outcomes: dict[tuple[str, str], list[int]] = defaultdict(list)
    rows = []
    for run in runs:
        exams = {}
        for stem in systems:
            f = Path(run) / f"{stem}.json"
            if f.exists():
                exams[stem] = slots([Question.model_validate(x) for x in json.loads(f.read_text(encoding="utf-8"))])
        for sa, sb in combinations([x for x in systems if x in exams], 2):
            for key in sorted(set(exams[sa]) & set(exams[sb])):
                qa, qb = exams[sa][key], exams[sb][key]
                ctx = format_context(retr.search(qa.topic, s.pipeline.top_k))
                try:
                    res = judge_pair(llm, qa, qb, ctx)
                except Exception as e:  # one failed call must not stop the run
                    rows.append({"run": Path(run).name, "a": sa, "b": sb, "slot": list(key), "error": str(e)[:300]})
                    continue
                outcomes[(sa, sb)].append({"a": 1, "b": -1, "tie": 0}[res])
                rows.append({"run": Path(run).name, "a": sa, "b": sb, "slot": list(key), "result": res,
                             "a_id": qa.id, "b_id": qb.id})
                print(f"{Path(run).name} {sa} vs {sb} {key}: {res}", flush=True)
    lines = ["| A | B | slots | A wins | ties | B wins | win - loss rate (95% CI) |", "|---|---|---|---|---|---|---|"]
    summary = []
    for (sa, sb), o in outcomes.items():
        m, lo, hi = win_ci(o)
        w, t, l_ = o.count(1), o.count(0), o.count(-1)
        lines.append(f"| {SYSTEMS.get(sa, sa)} | {SYSTEMS.get(sb, sb)} | {len(o)} | {w} | {t} | {l_} | "
                     f"{m:+.2f} [{lo:+.2f}, {hi:+.2f}] |")
        summary.append({"a": sa, "b": sb, "n": len(o), "a_wins": w, "ties": t, "b_wins": l_,
                        "net": m, "ci": [lo, hi]})
    text = "\n".join(lines) + "\n\nA system wins a slot only if it wins with both orders; otherwise tie.\n"
    (out / "pairwise_results.md").write_text(text, encoding="utf-8")
    (out / "pairwise_results.json").write_text(json.dumps({"summary": summary, "rows": rows}, indent=1),
                                               encoding="utf-8")
    print(text)
    return {"summary": summary, "rows": rows}

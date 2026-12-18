"""single agent + RAG + rule-based critic: blueprint rebuild and the critic -> reviser loop (no LLM)."""
import json
from pathlib import Path

from exam_orchestra import iwf
from exam_orchestra.baselines import blueprint_from_questions, single_rag_iwf
from exam_orchestra.schemas import Question

FLAWED = dict(topic="T", bloom="understand", stem="Which transform keeps parallel lines parallel?",
              options=["Projective", "Perspective",
                       "An affine transform, because it preserves parallelism and ratios along every line in the plane",
                       "Fisheye"], answer_index=2, explanation="x")
CLEAN = dict(topic="T", bloom="understand", stem="Which transform keeps parallel lines parallel?",
             options=["Projective transform", "Affine transform", "Perspective transform", "Fisheye mapping"],
             answer_index=1, explanation="x")


class Gen:
    def __init__(self):
        self.calls = 0

    def run(self, topic, bloom, avoid=None, part=None):
        self.calls += 1
        return Question(id=f"q{self.calls}", **{**FLAWED, "topic": topic, "bloom": bloom}), []


class Rev:
    def __init__(self):
        self.feedback = []

    def run(self, q, j):
        self.feedback.append(j.feedback)
        return Question(id=q.id, revisions=q.revisions + 1, **{**CLEAN, "topic": q.topic, "bloom": q.bloom})


def test_fixtures_trigger_and_clear_the_critic():
    assert iwf.critique(Question(id="a", **FLAWED))
    assert not iwf.critique(Question(id="b", **CLEAN))


def test_critic_sends_flawed_question_to_reviser_once_and_keeps_slot_order():
    bp = blueprint_from_questions([Question(id=str(i), **{**CLEAN, "topic": t, "bloom": b})
                                   for i, (t, b) in enumerate([("A", "remember"), ("A", "apply"), ("B", "analyze")])])
    assert [(t.topic, t.n_questions, t.bloom_levels) for t in bp.topics] == [("A", 2, ["remember", "apply"]),
                                                                            ("B", 1, ["analyze"])]
    rev = Rev()
    qs, trace = single_rag_iwf(Gen(), rev, bp, max_revisions=2)
    assert [(q.topic, q.bloom, q.revisions) for q in qs] == [("A", "remember", 1), ("A", "apply", 1), ("B", "analyze", 1)]
    assert len(rev.feedback) == 3 and all("Item-writing flaws" in f for f in rev.feedback)
    assert all(len(t["attempts"]) == 2 and t["attempts"][0]["critic_fired"] and not t["attempts"][1]["iwf_flaws"]
               for t in trace)


def test_blueprint_rebuild_matches_a_real_run():
    f = Path(__file__).resolve().parents[1] / "results/final/final1/exam_single_rag.json"
    qs = [Question.model_validate(x) for x in json.loads(f.read_text(encoding="utf-8"))]
    bp = blueprint_from_questions(qs)
    slots = [(t.topic, t.bloom_levels[i]) for t in bp.topics for i in range(t.n_questions)]
    assert slots == [(q.topic, q.bloom) for q in qs] and len(slots) == 30

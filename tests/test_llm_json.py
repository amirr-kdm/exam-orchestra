from exam_orchestra.llm import extract_json


def test_latex_in_json_survives():
    raw = '```json\n{"stem": "Matrix $\\text{K}$, $\\frac{1}{2}$, $\\alpha$", "note": "a\\nb"}\n```'
    d = extract_json(raw)
    assert d["stem"] == "Matrix $\\text{K}$, $\\frac{1}{2}$, $\\alpha$"
    assert d["note"] == "a\nb"  # a real JSON newline is left alone


def test_unknown_latex_and_escaped_backslash():
    raw = '{"a": "$\\mathbb{R}^2$ and $\\R$ and $\\mathscr{A}$", "b": "already \\\\text ok", "c": "caf\\u00e9\\tX"}'
    d = extract_json(raw)
    assert d["a"] == "$\\mathbb{R}^2$ and $\\R$ and $\\mathscr{A}$"
    assert d["b"] == "already \\text ok"
    assert d["c"] == "café\tX"


def test_skeleton_hides_schema_keywords():
    from exam_orchestra.agents import _JudgeOut
    from exam_orchestra.llm import inline_refs, skeleton
    sk = skeleton(inline_refs(_JudgeOut.model_json_schema()))
    assert list(sk) == ["option_checks", "solution", "own_answer", "scores", "feedback"]  # check + solve before scoring
    assert sk["scores"]["grounded"] == "<integer 1-5>"
    assert "description" not in sk and "$defs" not in str(sk)


def test_judge_disagreement_fails_question():
    from exam_orchestra.agents import Judge
    from exam_orchestra.schemas import Question
    from tests.fakes import FakeLLM
    q = Question(id="q1", topic="t", bloom="remember", stem="s?", options=["a", "b", "c", "d"],
                 answer_index=0, explanation="e", evidence_chunk_ids=[])
    j = Judge(FakeLLM(), {}).run(q, [])  # the fake judge solves it as D, marked answer is A
    assert not j.passed and j.scores.correct_answer <= 2


def test_fix_evidence_ids_maps_typos_to_shown_chunks():
    from exam_orchestra.agents import fix_evidence_ids
    from exam_orchestra.schemas import Chunk
    ctx = [Chunk(id="3- Camera Parameters Extrinsics and Intrinsic#18", source="x", page=1, text="t"),
           Chunk(id="Lecture-Slides (1)#98", source="y", page=2, text="t")]
    got = fix_evidence_ids([" 3- Camera Parameters Extrinsict and Intrinsic#18", "Lecture-Slides (1)#98", "nope"], ctx)
    assert got == [c.id for c in ctx]


def test_near_duplicate_and_topic_cap():
    from exam_orchestra.agents import fix_total
    from exam_orchestra.graph import near_duplicate
    from exam_orchestra.schemas import ExamBlueprint, Question, TopicPlan

    def q(stem, ans):
        return Question(id="x", topic="t", bloom="apply", stem=stem, options=[ans, "o1", "o2", "o3"],
                        answer_index=0, explanation="e", evidence_chunk_ids=[])
    a = q("How many equations and unknowns does inverse kinematics of a 6-DOF arm have?", "12 equations, 6 unknowns")
    b = q("For a 6-DOF arm, inverse kinematics gives how many equations and unknowns?", "12 equations and 6 unknowns")
    c = q("Where do parallel lines meet under central projection?", "At a vanishing point")
    assert near_duplicate(a, b) and not near_duplicate(a, c)

    bp = ExamBlueprint(topics=[TopicPlan(topic=f"t{i}", n_questions=n, bloom_levels=["apply"])
                               for i, n in enumerate([5, 4, 1, 1, 1, 1, 1, 1])])
    out = fix_total(bp, 15)
    assert sum(t.n_questions for t in out.topics) == 15 and max(t.n_questions for t in out.topics) <= 2


def test_judge_fails_question_with_two_true_options():
    import json as _json
    from exam_orchestra.agents import Judge
    from exam_orchestra.schemas import Question
    from tests.fakes import FakeLLM

    class TwoTrue(FakeLLM):
        def chat(self, role, system, user, max_tokens=None, response_format=None):
            return _json.dumps({"option_checks": {l: {"verdict": "true" if l in "CD" else "false",
                                                       "reason": "r"} for l in "ABCD"},
                                "solution": "s", "own_answer": "D",
                                "scores": dict(grounded=5, correct_answer=5, clarity=5,
                                               distractor_quality=5, bloom_match=5), "feedback": "none"})
    q = Question(id="q1", topic="t", bloom="remember", stem="s?", options=["a", "b", "c", "d"],
                 answer_index=3, explanation="e", evidence_chunk_ids=[])
    j = Judge(TwoTrue(), {}).run(q, [])
    assert not j.passed and j.true_options == "CD" and "exactly one" in j.feedback


def test_evaluator_prompt_is_separate_and_frozen():
    from exam_orchestra import prompts
    assert prompts.EVALUATOR != prompts.JUDGE
    assert "correct\nANSWER to the question" in prompts.EVALUATOR  # the rubric as frozen after exp30c

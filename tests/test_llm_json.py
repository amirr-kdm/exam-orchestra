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
    assert list(sk) == ["solution", "own_answer", "scores", "feedback"]  # solve before scoring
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

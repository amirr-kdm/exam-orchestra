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
    assert set(sk) == {"scores", "feedback"}
    assert sk["scores"]["grounded"] == "<integer 1-5>"
    assert "description" not in str(sk)

from exam_orchestra.llm import extract_json


def test_latex_in_json_survives():
    raw = '```json\n{"stem": "Matrix $\\text{K}$, $\\frac{1}{2}$, $\\alpha$", "note": "a\\nb"}\n```'
    d = extract_json(raw)
    assert d["stem"] == "Matrix $\\text{K}$, $\\frac{1}{2}$, $\\alpha$"
    assert d["note"] == "a\nb"  # a real JSON newline is left alone

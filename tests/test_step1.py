from exam_orchestra.config import load_settings
from exam_orchestra.llm import extract_json
from exam_orchestra.schemas import RubricScores


def test_config_loads():
    s = load_settings("configs/default.yaml")
    assert s.llm.model_for("judge")
    assert s.llm.temperature_for("judge") == 0.0


def test_extract_json_from_fenced_reply():
    assert extract_json('Sure!\n```json\n{"a": 1}\n```') == {"a": 1}


def test_rubric_mean():
    r = RubricScores(grounded=5, correct_answer=5, clarity=4, distractor_quality=3, bloom_match=3)
    assert r.mean == 4.0

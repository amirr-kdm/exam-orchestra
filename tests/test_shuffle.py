"""Answer position: options are shuffled deterministically, the correct answer text is kept."""
from collections import Counter

from exam_orchestra.iwf import check, shuffle_options
from exam_orchestra.schemas import Question


def q(i, **kw):
    base = dict(id=f"id{i}", topic="T", bloom="understand", stem=f"Question number {i}?",
                options=["alpha", "beta", "gamma", "delta"], answer_index=1, explanation="Option B is right.")
    return Question(**{**base, **kw})


def test_answer_text_kept_and_deterministic():
    for i in range(50):
        a = q(i)
        s1, s2 = shuffle_options(a), shuffle_options(a)
        assert s1 == s2
        assert s1.options[s1.answer_index] == "beta" and sorted(s1.options) == sorted(a.options)
        assert s1.explanation == f"Option {'ABCD'[s1.answer_index]} is right."


def test_positions_spread_over_all_four():
    pos = Counter(shuffle_options(q(i)).answer_index for i in range(400))
    assert set(pos) == {0, 1, 2, 3} and min(pos.values()) > 60


def test_numeric_options_sorted_ascending():
    s = shuffle_options(q(0, options=["30 m", "10 m", "40 m", "20 m"], answer_index=0))
    assert s.options == ["10 m", "20 m", "30 m", "40 m"] and s.options[s.answer_index] == "30 m"
    assert not check(s)["lost_sequence"]

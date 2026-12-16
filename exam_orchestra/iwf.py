"""Rule-based item-writing-flaw (IWF) checks for multiple-choice questions.

The 1-5 rubric scores of the LLM evaluator saturate near the top (ceiling effect), so we also count
concrete, objective flaws. The checks follow the item-writing-flaw literature (Haladyna et al. 2002;
Tarrant et al. 2006; Moore et al. 2023/2024, whose 19-criterion rubric mixes rules and LLM calls).
Only the flaws that a rule can detect are implemented here; flaws that need judgement
(implausible distractors, more than one correct answer, unclear stem) are left to the human
evaluation and the LLM evaluator. Each check is binary: True means the flaw is present.

A question with fewer than 2 flaws is counted as "acceptable" (the threshold used by Moore et al.).
"""
from __future__ import annotations

import re
from collections import Counter

from .schemas import Question

WORD = re.compile(r"[a-z0-9]+")
STOP = set("""a an the of to in on for and or is are be by with as at from that this these those it its
which what when where who how why not no do does can could would should will may than then into
over under between each any some such their there they them we you your our""".split())
ABSOLUTE = re.compile(r"\b(always|never|all|none|only|every|completely|absolutely|impossible|must)\b", re.I)
VAGUE = re.compile(r"\b(often|usually|frequently|occasionally|rarely|sometimes|generally|typically|commonly|seldom)\b", re.I)
NEGATIVE_STEM = re.compile(r"\b(not|except|least|false|incorrect)\b", re.I)
ALL_NONE = re.compile(r"\b(all|none|both|neither) of the (above|options|choices|answers)\b", re.I)
NUMBER = re.compile(r"^\s*[-+]?\$?\d+(?:[.,]\d+)?\s*\S{0,6}\s*$")

FLAWS = {
    "all_or_none_of_the_above": "An option is 'all/none of the above' (or 'both/neither').",
    "absolute_terms": "An option uses absolute words (always, never, only, ...), which test-wise students rule out.",
    "vague_terms": "An option uses vague frequency words (often, usually, ...).",
    "negative_stem": "The stem is negatively worded (NOT, EXCEPT, ...).",
    "longest_option_correct": "The correct option is clearly the longest (>=1.5x the mean of the others).",
    "word_repeat": "A content word from the stem appears in the correct option and in no distractor (clang clue).",
    "convergence": "The correct option shares the most words with the other options (convergence cue).",
    "lost_sequence": "Numeric options are not in ascending or descending order.",
    "duplicate_options": "Two options are identical or nearly identical.",
    "answer_in_stem": "The correct option appears word for word in the stem.",
}


def _words(s: str) -> set[str]:
    return {w for w in WORD.findall(s.lower()) if w not in STOP and len(w) > 2}


def _num(s: str) -> float | None:
    if not NUMBER.match(s):
        return None
    try:
        return float(re.sub(r"[^\d.\-+]", "", s.replace(",", "")))
    except ValueError:
        return None


def check(q: Question) -> dict[str, bool]:
    opts, k = q.options, q.answer_index
    correct, others = opts[k], [o for i, o in enumerate(opts) if i != k]
    words = [_words(o) for o in opts]
    stem_w = _words(q.stem)

    lens = [len(o) for o in opts]
    mean_others = sum(len(o) for o in others) / len(others)

    clue = (stem_w & words[k]) - set().union(*(words[i] for i in range(len(opts)) if i != k))

    def shared(i: int) -> int:
        return sum(len(words[i] & words[j]) for j in range(len(opts)) if j != i)
    share = [shared(i) for i in range(len(opts))]

    nums = [_num(o) for o in opts]
    lost = all(n is not None for n in nums) and nums != sorted(nums) and nums != sorted(nums, reverse=True)

    norm = [" ".join(WORD.findall(o.lower())) for o in opts]
    # duplicates are judged on ALL tokens (numbers and short symbols too), so '1 units' vs '2 units'
    # or 'n' vs 'n+1' are not flagged as near-identical
    toks = [set(WORD.findall(o.lower())) | set(re.findall(r"[^\w\s]", o)) for o in opts]
    exact = [re.sub(r"\s+", " ", o.lower()).strip(" .") for o in opts]
    dup = len(set(exact)) < len(exact) or any(
        len(toks[i] | toks[j]) >= 3 and len(toks[i] & toks[j]) / len(toks[i] | toks[j]) >= 0.9
        for i in range(len(opts)) for j in range(i + 1, len(opts)))

    return {
        "all_or_none_of_the_above": any(ALL_NONE.search(o) for o in opts),
        "absolute_terms": any(ABSOLUTE.search(o) for o in opts),
        "vague_terms": any(VAGUE.search(o) for o in opts),
        "negative_stem": bool(NEGATIVE_STEM.search(q.stem)),
        "longest_option_correct": lens[k] == max(lens) and lens[k] >= 1.5 * mean_others,
        "word_repeat": bool(clue),
        "convergence": share[k] > 0 and share[k] == max(share) and share.count(max(share)) == 1,
        "lost_sequence": lost,
        "duplicate_options": dup,
        "answer_in_stem": len(norm[k]) > 3 and norm[k] in " ".join(WORD.findall(q.stem.lower())),
    }


def summarize(questions: list[Question]) -> dict:
    """Mean flaws per question, share of acceptable questions (<2 flaws) and how often each flaw occurs."""
    checks = [check(q) for q in questions]
    counts = [sum(c.values()) for c in checks]
    per_flaw = Counter(f for c in checks for f, v in c.items() if v)
    n = max(len(questions), 1)
    return {
        "n": len(questions),
        "mean_flaws": sum(counts) / n,
        "acceptable_pct": 100 * sum(c < 2 for c in counts) / n,
        "per_flaw_pct": {f: 100 * per_flaw[f] / n for f in FLAWS},
    }

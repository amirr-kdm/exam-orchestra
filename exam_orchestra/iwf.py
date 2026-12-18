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

import random
import re
from collections import Counter

from .schemas import Question

WORD = re.compile(r"[a-z0-9]+")
STOP = set("""a an the of to in on for and or is are be by with as at from that this these those it its
which what when where who how why not no do does can could would should will may than then into
over under between each any some such their there they them we you your our""".split())
# 'all', 'every' and 'must' are left out: in technical definitions they are often part of the correct
# statement (e.g. "albedo 1 = reflects ALL incoming radiation"); flagging them made the critic remove
# correct content (found by hand in the abl1 traces).
ABSOLUTE = re.compile(r"\b(always|never|only|completely|absolutely|impossible)\b", re.I)
VAGUE = re.compile(r"\b(often|usually|frequently|occasionally|rarely|sometimes|generally|typically|commonly|seldom)\b", re.I)
NEGATIVE_STEM = re.compile(r"\b(not|except|least|false|incorrect)\b", re.I)
ALL_NONE = re.compile(r"\b(all|none|both|neither) of the (above|options|choices|answers)\b", re.I)
NUMBER = re.compile(r"^\s*[-+]?\$?\d+(?:[.,]\d+)?\s*\S{0,6}\s*$")

FLAWS = {
    "all_or_none_of_the_above": "An option is 'all/none of the above' (or 'both/neither').",
    "absolute_terms": "An option uses absolute words (always, never, only, completely, ...), which test-wise students rule out.",
    "vague_terms": "An option uses vague frequency words (often, usually, ...).",
    "negative_stem": "The stem is negatively worded (NOT, EXCEPT, ...).",
    "longest_option_correct": "The correct option is clearly the longest (>=1.5x the mean of the others).",
    "word_repeat": "A content word from the stem appears in the correct option and in no distractor (clang clue).",
    "convergence": "The correct option shares the most words with the other options (convergence cue).",
    "lost_sequence": "Numeric options are not in ascending or descending order.",
    "duplicate_options": "Two options are identical (after normalising case, spaces and a final full stop).",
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
    # Only options that are identical after normalising case, spaces and a final full stop count as
    # duplicates. Word-overlap tests gave false alarms on deliberate distractors such as [4,8] vs [8,4],
    # '1 units' vs '2 units' or 'proportional' vs 'inversely proportional'.
    exact = [re.sub(r"\s+", " ", o.lower()).strip(" .") for o in opts]
    dup = len(set(exact)) < len(exact)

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


# ---------- the IWF critic: a rule-based agent in the judge -> revise loop ----------
# Flags the critic acts on. 'convergence' is left out: it is a weak statistical cue and its fix
# ("make the options share fewer words") tends to make distractors less plausible.
CRITIC_FLAGS = [f for f in FLAWS if f != "convergence"]

FIX = {
    "all_or_none_of_the_above": "Replace the 'all/none of the above' option with a specific, plausible wrong answer.",
    "absolute_terms": "Remove absolute words ({words}) from the options; a test-wise student rules such options out.",
    "vague_terms": "Remove vague frequency words ({words}) from the options; make each option precise.",
    "negative_stem": "Rewrite the stem positively (avoid NOT/EXCEPT/LEAST); ask for the correct statement instead.",
    "longest_option_correct": "The correct option is much longer than the others; shorten it or make the "
                              "distractors equally detailed so length does not give the answer away.",
    "word_repeat": "The word(s) {words} appear in the stem and only in the correct option, which gives the answer "
                   "away; rephrase the correct option or use them in distractors too.",
    "lost_sequence": "Put the numeric options in ascending order.",
    "duplicate_options": "Two options are identical; replace one with a different plausible wrong answer.",
    "answer_in_stem": "The stem contains the correct option word for word; rephrase the stem.",
}


def critique(q: Question, flags: list[str] | None = None) -> list[str]:
    """Concrete fix instructions for the flaws found (empty list = no flaw the critic acts on)."""
    flags = CRITIC_FLAGS if flags is None else flags
    found = [f for f, v in check(q).items() if v and f in flags]
    msgs = []
    for f in found:
        words = ""
        if f == "absolute_terms":
            words = ", ".join(sorted({m.group(0).lower() for o in q.options for m in ABSOLUTE.finditer(o)}))
        elif f == "vague_terms":
            words = ", ".join(sorted({m.group(0).lower() for o in q.options for m in VAGUE.finditer(o)}))
        elif f == "word_repeat":
            others = set().union(*(_words(o) for i, o in enumerate(q.options) if i != q.answer_index))
            words = ", ".join(sorted((_words(q.stem) & _words(q.options[q.answer_index])) - others))
        msgs.append(FIX[f].format(words=words))
    return msgs


# ---------- answer position ----------
# LLMs put the correct answer mostly in A or B (measured on the final runs: D almost never), so a student who
# always answers "B" beats chance by far. Every new question gets its options shuffled, deterministically from
# its id so a rerun gives the same exam; numeric options are put in ascending order instead (lost_sequence).
_LETTER_REF = re.compile(r"\b(option|answer|choice)\s*\(?([A-D])\)?", re.I)


def shuffle_options(q: Question) -> Question:
    nums = [_num(o) for o in q.options]
    if all(v is not None for v in nums):
        order = sorted(range(4), key=lambda i: nums[i])
    else:
        order = list(range(4))
        random.Random(f"{q.id}|{q.stem}").shuffle(order)
    new_of_old = {old: new for new, old in enumerate(order)}
    expl = _LETTER_REF.sub(lambda m: f"{m.group(1)} {'ABCD'[new_of_old['ABCD'.index(m.group(2).upper())]]}",
                           q.explanation)
    return q.model_copy(update={"options": [q.options[i] for i in order],
                                "answer_index": new_of_old[q.answer_index], "explanation": expl})

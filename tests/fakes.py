"""A scripted stand-in for the LLM so the whole system can be tested offline, without a GPU."""
import json
import re

from exam_orchestra.config import LLMConfig
from exam_orchestra.llm import LLM, Usage, extract_json  # noqa: F401


class FakeLLM(LLM):
    def __init__(self, judge_scores=None):
        self.usage = Usage()
        self.cfg = LLMConfig()
        self.client = None
        # judge_scores: list of score dicts returned in order (lets a test force fail -> pass)
        self.judge_scores = list(judge_scores or [])

    def chat(self, role, system, user, max_tokens=None, response_format=None):
        self.usage.calls += 1
        self.usage.by_role[role] = self.usage.by_role.get(role, 0) + 1
        if role == "planner":
            return json.dumps({"topics": [
                {"topic": "normalization", "n_questions": 2, "bloom_levels": ["apply"]},
                {"topic": "transactions", "n_questions": 1, "bloom_levels": ["understand"]}]})
        if role in ("generator", "reviser", "single"):
            return "```json\n" + json.dumps({
                "stem": "Which normal form requires every determinant to be a superkey?",
                "options": ["1NF", "2NF", "3NF", "BCNF"], "answer_index": 3,
                "explanation": "BCNF: for every X -> Y, X is a superkey.",
                "evidence_chunk_ids": ["databases#0"]}) + "\n```"
        if role in ("judge", "evaluator"):
            s = self.judge_scores.pop(0) if self.judge_scores else dict(
                grounded=5, correct_answer=5, clarity=5, distractor_quality=4, bloom_match=4)
            # the correct option is the one about BCNF, wherever the shuffle put it
            m = re.search(r'"([A-D])": "BCNF', user)
            right = m.group(1) if m else "D"
            return json.dumps({"option_checks": {
                l: {"verdict": "true" if l == right else "false", "reason": "r"} for l in "ABCD"},
                "solution": "BCNF needs every determinant to be a superkey.", "own_answer": right,
                               "scores": s, "feedback": "none"})
        if role == "pairwise":  # prefers whichever question is shown first -> position bias -> ties
            return json.dumps({"reason": "r", "winner": "1"})
        raise ValueError(role)

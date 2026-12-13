"""Data contracts passed between agents.

Agents never exchange free text: each one returns a typed object. This makes
the graph testable and lets us validate LLM output (bad JSON = retry).
"""
from __future__ import annotations

from typing import Literal

from pydantic import BaseModel, Field

Bloom = Literal["remember", "understand", "apply", "analyze"]


class Chunk(BaseModel):
    """A piece of slide text, the unit of retrieval (RAG)."""
    id: str
    source: str          # file name
    page: int            # slide/page number, so every question can cite its source
    text: str


class TopicPlan(BaseModel):
    """One line of the exam blueprint made by the planner (orchestrator)."""
    topic: str
    n_questions: int = Field(ge=1)
    bloom_levels: list[Bloom]


class ExamBlueprint(BaseModel):
    topics: list[TopicPlan]


class Question(BaseModel):
    """A multiple-choice question plus the evidence it is grounded in."""
    id: str
    topic: str
    bloom: Bloom
    stem: str
    options: list[str] = Field(min_length=4, max_length=4)
    answer_index: int = Field(ge=0, le=3)
    explanation: str
    evidence_chunk_ids: list[str] = Field(default_factory=list)
    revisions: int = 0


class RubricScores(BaseModel):
    """Scores 1-5 from the judge. 'grounded' = answer is supported by the slides."""
    grounded: int = Field(ge=1, le=5)
    correct_answer: int = Field(ge=1, le=5)
    clarity: int = Field(ge=1, le=5)
    distractor_quality: int = Field(ge=1, le=5)
    bloom_match: int = Field(ge=1, le=5)

    @property
    def mean(self) -> float:
        vals = [self.grounded, self.correct_answer, self.clarity,
                self.distractor_quality, self.bloom_match]
        return sum(vals) / len(vals)


class Judgement(BaseModel):
    question_id: str
    scores: RubricScores
    feedback: str        # concrete instructions the reviser can act on
    passed: bool = False
    own_answer: str = ""   # the letter the judge got when solving it from the evidence
    solution: str = ""
    option_checks: dict = Field(default_factory=dict)  # per option: verdict + reason, for the trace
    true_options: str = ""  # options the judge found true, e.g. "C" (good) or "BC" (two correct answers)

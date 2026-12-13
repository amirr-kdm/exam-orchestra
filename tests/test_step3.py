from exam_orchestra.agents import Generator, Judge, Planner, Reviser, fix_total
from exam_orchestra.ingest import load_corpus
from exam_orchestra.retriever import BM25Retriever
from exam_orchestra.schemas import ExamBlueprint, TopicPlan
from tests.fakes import FakeLLM

BAD = dict(grounded=2, correct_answer=3, clarity=4, distractor_quality=2, bloom_match=3)


def setup():
    chunks = load_corpus(["data/sample/databases.md"], chunk_chars=300)
    return chunks, BM25Retriever(chunks), {c.id: c for c in chunks}


def test_planner_total_matches_request():
    chunks, _, _ = setup()
    bp = Planner(FakeLLM()).run(chunks, n_questions=5)
    assert sum(t.n_questions for t in bp.topics) == 5


def test_fix_total_trims():
    bp = ExamBlueprint(topics=[TopicPlan(topic="a", n_questions=4, bloom_levels=["apply"]),
                               TopicPlan(topic="b", n_questions=3, bloom_levels=["apply"])])
    assert sum(t.n_questions for t in fix_total(bp, 3).topics) == 3


def test_generate_judge_revise_cycle():
    chunks, r, by_id = setup()
    llm = FakeLLM(judge_scores=[BAD])
    q, ctx = Generator(llm, r).run("normalization", "apply")
    j = Judge(llm, by_id).run(q, ctx)
    assert not j.passed                      # grounded=2 must fail
    q2 = Reviser(llm, r).run(q, j)
    assert q2.revisions == 1 and q2.id == q.id
    assert Judge(llm, by_id).run(q2, ctx).passed

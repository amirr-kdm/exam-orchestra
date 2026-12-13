from exam_orchestra.agents import Generator, Judge, Planner, Reviser
from exam_orchestra.graph import build_exam_graph
from exam_orchestra.ingest import load_corpus
from exam_orchestra.retriever import BM25Retriever
from tests.fakes import FakeLLM


def test_full_graph_runs_offline():
    chunks = load_corpus(["data/sample/databases.md"], chunk_chars=300)
    r, by_id = BM25Retriever(chunks), {c.id: c for c in chunks}
    llm = FakeLLM()
    g = build_exam_graph(chunks, Planner(llm), Generator(llm, r), Judge(llm, by_id), Reviser(llm, r))
    out = g.invoke({"n_questions": 3})
    # the fake model always writes the same stem, so dedup keeps one and the orchestrator replans
    assert len(out["accepted"]) == 1
    assert out["round"] == 2
    assert llm.usage.by_role["planner"] == 2

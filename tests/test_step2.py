from exam_orchestra.ingest import load_corpus
from exam_orchestra.retriever import BM25Retriever, format_context


def corpus():
    return load_corpus(["data/sample/databases.md"], chunk_chars=300)


def test_chunks_keep_source_and_page():
    chunks = corpus()
    assert len(chunks) >= 3
    assert all(c.source == "databases" and c.page >= 1 for c in chunks)


def test_bm25_finds_the_right_chunk():
    r = BM25Retriever(corpus())
    top = r.search("BCNF superkey dependency", k=1)[0]
    assert "BCNF" in top.text


def test_context_is_tagged_with_ids():
    ctx = format_context(corpus()[:1])
    assert 'id="databases#0"' in ctx


def test_chunk_cache_roundtrip(tmp_path):
    from exam_orchestra.ingest import load_chunks, save_chunks
    chunks = corpus()
    save_chunks(chunks, tmp_path / "chunks.json")
    assert load_chunks(tmp_path / "chunks.json") == chunks

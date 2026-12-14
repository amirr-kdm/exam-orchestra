from unittest.mock import patch

from exam_orchestra import cli
from exam_orchestra.ingest import load_corpus, save_chunks
from tests.fakes import FakeLLM


def test_experiment_end_to_end_offline(tmp_path):
    save_chunks(load_corpus(["data/sample/databases.md"], 300), tmp_path / "chunks.json")
    cfg = tmp_path / "cfg.yaml"  # offline: keyword retrieval, no embedding server
    cfg.write_text(open("configs/default.yaml").read().replace('backend: "hybrid"', 'backend: "bm25"'))
    with patch.object(cli, "LLM", lambda cfg: FakeLLM()):
        cli.main(["--config", str(cfg), "experiment", str(tmp_path / "chunks.json"), "--n", "3", "--out", str(tmp_path)])
    assert (tmp_path / "results.md").exists()
    assert (tmp_path / "exam_multi.moodle.xml").read_text().startswith("<?xml")


def test_rescore_pools_runs_offline(tmp_path):
    save_chunks(load_corpus(["data/sample/databases.md"], 300), tmp_path / "chunks.json")
    cfg = tmp_path / "cfg.yaml"
    cfg.write_text(open("configs/default.yaml").read().replace('backend: "hybrid"', 'backend: "bm25"'))
    with patch.object(cli, "LLM", lambda cfg: FakeLLM()):
        for run in ("r1", "r2"):
            cli.main(["--config", str(cfg), "experiment", str(tmp_path / "chunks.json"), "--n", "2",
                      "--out", str(tmp_path / run)])
        cli.main(["--config", str(cfg), "rescore", str(tmp_path / "chunks.json"),
                  "--runs", str(tmp_path / "r1"), str(tmp_path / "r2"), "--out", str(tmp_path / "rs")])
    md = (tmp_path / "rs" / "rescore_results.md").read_text()
    assert "[pooled]" in md and "[r2]" in md

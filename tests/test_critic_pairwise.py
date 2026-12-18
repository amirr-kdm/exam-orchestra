import json
from unittest.mock import patch

from exam_orchestra import cli
from exam_orchestra.iwf import critique
from exam_orchestra.ingest import load_corpus, save_chunks
from exam_orchestra.schemas import Question
from tests.fakes import FakeLLM

FLAWED = {"stem": "Which normal form requires every determinant to be a superkey?",
          "options": ["Only 1NF", "Always 2NF", "3NF", "BCNF, where every determinant is a superkey of the relation"],
          "answer_index": 3, "explanation": "BCNF.", "evidence_chunk_ids": ["databases#0"]}


class FlawedGenLLM(FakeLLM):
    """Generator writes a flawed question; the reviser returns the clean one."""
    def chat(self, role, system, user, max_tokens=None, response_format=None):
        if role == "generator":
            self.usage.calls += 1
            return json.dumps(FLAWED)
        return super().chat(role, system, user, max_tokens, response_format)


def test_critique_messages():
    q = Question(id="x", topic="t", bloom="remember", explanation="e", **{k: FLAWED[k] for k in ("stem", "options", "answer_index")})
    msgs = " ".join(critique(q))
    assert "only" in msgs and "always" in msgs and "longer" in msgs and "determinant" in msgs


def _setup(tmp_path):
    save_chunks(load_corpus(["data/sample/databases.md"], 300), tmp_path / "chunks.json")
    cfg = tmp_path / "cfg.yaml"
    cfg.write_text(open("configs/default.yaml").read().replace('backend: "hybrid"', 'backend: "bm25"'))
    return cfg


def test_ablation_critic_sends_flawed_question_back(tmp_path):
    cfg = _setup(tmp_path)
    with patch.object(cli, "LLM", lambda c: FlawedGenLLM()):
        cli.main(["--config", str(cfg), "ablation", str(tmp_path / "chunks.json"), "--n", "3", "--out", str(tmp_path)])
    base = json.loads((tmp_path / "trace_multi.json").read_text())
    crit = json.loads((tmp_path / "trace_multi_iwf.json").read_text())
    assert all(len(r["attempts"]) == 1 for r in base)          # judge accepts at once
    assert all(r["attempts"][0]["critic_fired"] for r in crit)  # critic sends it back
    assert all(r["status"] == "accepted" and r["attempts"][-1]["iwf_flaws"] == [] for r in crit)
    fixed = json.loads((tmp_path / "exam_multi_iwf.json").read_text())
    assert sorted(fixed[0]["options"]) == ["1NF", "2NF", "3NF", "BCNF"] and fixed[0]["revisions"] == 1
    assert fixed[0]["options"][fixed[0]["answer_index"]] == "BCNF"  # options shuffled, answer kept
    assert "multi-agent + IWF critic" in (tmp_path / "results.md").read_text()


def test_pairwise_offline_position_bias_gives_ties(tmp_path):
    cfg = _setup(tmp_path)
    with patch.object(cli, "LLM", lambda c: FakeLLM()):
        cli.main(["--config", str(cfg), "experiment", str(tmp_path / "chunks.json"), "--n", "3", "--out", str(tmp_path / "r1")])
        with patch("exam_orchestra.pairwise.LLM", lambda c: FakeLLM()):
            cli.main(["--config", str(cfg), "pairwise", str(tmp_path / "chunks.json"), "--runs", str(tmp_path / "r1"),
                      "--out", str(tmp_path / "pw")])
    res = json.loads((tmp_path / "pw" / "pairwise_results.json").read_text())
    assert res["summary"] and all(s["ties"] == s["n"] for s in res["summary"])


def test_experiment_with_critic_four_systems(tmp_path):
    cfg = _setup(tmp_path)
    with patch.object(cli, "LLM", lambda c: FlawedGenLLM()):
        cli.main(["--config", str(cfg), "experiment", str(tmp_path / "chunks.json"), "--n", "3",
                  "--out", str(tmp_path), "--with-critic"])
    md = (tmp_path / "results.md").read_text()
    for name in ("multi-agent (ours)", "multi-agent + IWF critic", "single agent + RAG", "single agent, no RAG"):
        assert name in md

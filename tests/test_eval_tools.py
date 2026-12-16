import json
import subprocess
import sys

from exam_orchestra.iwf import check, summarize
from exam_orchestra.schemas import Question


def q(stem, options, k=0, bloom="remember", qid="x"):
    return Question(id=qid, topic="t", bloom=bloom, stem=stem, options=options, answer_index=k, explanation="e")


def test_iwf_flags():
    c = check(q("Which of the following is NOT a join type?",
                ["Inner join returns matching rows from both tables always", "Left", "All of the above", "Cross"]))
    assert c["negative_stem"] and c["all_or_none_of_the_above"] and c["absolute_terms"] and c["longest_option_correct"]
    clean = check(q("What does SQL stand for?", ["Structured Query Language", "Simple Query List",
                                                 "Sequential Query Logic", "Standard Question Layer"]))
    assert sum(clean.values()) == 0
    assert check(q("Pick the number", ["3", "1", "2", "4"]))["lost_sequence"]
    assert summarize([q("a?", ["x", "y", "z", "w"])])["acceptable_pct"] == 100
    assert not check(q("Image height?", ["1 units", "2 units", "5 units", "10 units"]))["duplicate_options"]
    assert not check(q("Size?", ["n", "n+1", "n-1", "2n"]))["duplicate_options"]
    assert not check(q("Range?", ["[4,8]", "[2,4]", "[0.5,1]", "[8,4]"]))["duplicate_options"]
    assert check(q("Pick", ["The primary key", "The primary key.", "A foreign key", "An index"]))["duplicate_options"]


def _exams(run, n):
    run.mkdir(parents=True)
    for stem in ("exam_multi", "exam_single_rag", "exam_single"):
        qs = [q(f"Q{i} {stem}?", ["aa", "bb", "cc", "dd"], qid=f"{stem}{i}").model_dump() for i in range(n)]
        (run / f"{stem}.json").write_text(json.dumps(qs))


def test_human_eval_roundtrip(tmp_path):
    from openpyxl import load_workbook
    _exams(tmp_path / "r1", 4)
    _exams(tmp_path / "r2", 4)
    py = [sys.executable, "scripts/human_eval.py"]
    subprocess.run(py + ["make", str(tmp_path / "r1"), str(tmp_path / "r2"), "--per-system", "4",
                         "--out", str(tmp_path / "he")], check=True)
    key = json.loads((tmp_path / "he" / "human_eval_key.json").read_text())
    assert len(key) == 12 and {k["run"] for k in key} == {"r1", "r2"}
    for name in ("ann", "bob"):  # fill the form as two raters
        wb = load_workbook(tmp_path / "he" / "human_eval_form.xlsx")
        wb["Instructions"]["B1"] = name
        ws = wb["Rate"]
        for r in range(2, 14):
            for c, v in zip(range(9, 14), ["Yes", 4, 5, "remember", "Yes - as is"]):
                ws.cell(row=r, column=c, value=v)
        wb.save(tmp_path / f"{name}.xlsx")
    out = subprocess.run(py + ["score", str(tmp_path / "he" / "human_eval_key.json"),
                               str(tmp_path / "ann.xlsx"), str(tmp_path / "bob.xlsx")],
                         check=True, capture_output=True, text=True).stdout
    assert "| multi-agent (ours) | 8 | 100% |" in out and "exact agreement = 100%" in out


def test_iwf_report(tmp_path):
    _exams(tmp_path / "r1", 3)
    out = subprocess.run([sys.executable, "scripts/iwf_report.py", str(tmp_path / "r1")],
                         check=True, capture_output=True, text=True).stdout
    assert "multi-agent (ours) | 3 |" in out and "95% CI" in out

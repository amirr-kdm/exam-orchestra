"""Write the real examples of the report, copied verbatim from the result files.

Usage: python scripts/write_examples.py
The chosen examples are listed in EXAMPLES (found with scripts/pick_examples.py). For questions of the
multi-agent systems every attempt is shown from the trace (stem, options, rule-based flaws, judge verdicts,
feedback); for every question the final version and the frozen evaluator's scores are shown.
Writes results/final/examples.md and docs/report_fa/generated/examples.tex.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from exam_orchestra.iwf import check  # noqa: E402
from exam_orchestra.schemas import Question  # noqa: E402
F = ROOT / "results" / "final"
SYSTEM = {"exam_multi": "multi-agent (ours)", "exam_multi_iwf": "multi-agent + IWF critic",
          "exam_single_rag": "single agent + RAG", "exam_single": "single agent, no RAG"}
TRACE = {"exam_multi": "trace_multi.json", "exam_multi_iwf": "trace_multi_iwf.json"}

# (run, exam file stem, question id, English title, Persian title, Persian comment)
EXAMPLES: list[tuple[str, str, str, str, str, str]] = json.loads(
    (ROOT / "results" / "final" / "examples_selection.json").read_text(encoding="utf-8"))


def esc_text(s: str) -> str:
    s = s.replace("\\", r"\textbackslash{}")
    s = re.sub(r"([&%$#_{}])", r"\\\1", s)
    return s.replace("~", r"\textasciitilde{}").replace("^", r"\textasciicircum{}")


def esc(s: str) -> str:
    """Escape text for LaTeX but keep $...$ math the model wrote, so formulas render as formulas."""
    parts = re.split(r"(\$[^$]+\$)", s)
    return "".join(p if len(p) > 1 and p.startswith("$") and p.endswith("$") else esc_text(p) for p in parts)


def load(run: str, stem: str, qid: str):
    q = next(x for x in json.load(open(F / run / f"{stem}.json", encoding="utf-8")) if x["id"] == qid)
    sc = next((r for r in json.load(open(F / run / "scores.json", encoding="utf-8"))[SYSTEM[stem]]
               if r.get("id") == qid), {})
    attempts = []
    if stem in TRACE:
        row = next(r for r in json.load(open(F / run / TRACE[stem], encoding="utf-8"))
                   if (r.get("final_stem") or "").strip() == q["stem"].strip())
        attempts = row["attempts"]
    return q, sc, attempts


def scores_txt(s: dict) -> str:
    keys = ["grounded", "correct_answer", "clarity", "distractor_quality", "bloom_match"]
    return ", ".join(f"{k} {s[k]}" for k in keys if k in s)


def main() -> None:
    md, tex = ["# Real examples from the final runs", "",
               "Copied verbatim from `results/final/<run>/exam_*.json`, `trace_*.json` and `scores.json`.", ""], []
    for i, (run, stem, qid, title, fa_title, fa_note) in enumerate(EXAMPLES, 1):
        q, sc, att = load(run, stem, qid)
        md += [f"## {i}. {title}", "",
               f"System: **{SYSTEM[stem]}** · run `{run}` · id `{qid}` · topic: {q['topic']} · Bloom: {q['bloom']}", ""]
        tex += [r"\subsection{" + fa_title + "}",
                r"\noindent سیستم: \en{" + esc(SYSTEM[stem]) + r"}، اجرا: \en{" + run + r"}، شناسه: \code{" + qid +
                r"}، مبحث: \en{" + esc(q["topic"]) + r"}، سطح بلوم: \en{" + q["bloom"] + r"}\par", fa_note + r"\par",
                r"\begin{latin}\small"]
        if len(att) > 1:
            for a in att:
                md += [f"**Attempt {a['revision'] + 1}** (revision {a['revision']}) — judge mean {a['mean']:.1f}, "
                       f"{'passed' if a['passed'] else 'sent back'}; options the judge found correct: "
                       f"{a.get('true_options') or '-'} (marked {a.get('marked_answer')}); rule-based flaws: "
                       f"{', '.join(a['iwf_flaws']) or 'none'}{'; critic fired' if a.get('critic_fired') else ''}", "",
                       f"> {a['stem']}", ">"]
                md += [f"> {'ABCD'[k]}. {o}" + (" ✔" if 'ABCD'[k] == a.get('marked_answer') else "")
                       for k, o in enumerate(a.get("options", []))]
                md += ["", f"Feedback: {a['feedback']}", ""]
                tex += [r"\noindent\textbf{Attempt " + str(a["revision"] + 1) + r"} --- judge mean " + f"{a['mean']:.1f}, " +
                        ("passed" if a["passed"] else "sent back") + "; correct options found by the judge: " +
                        esc(a.get("true_options") or "-") + " (marked " + esc(a.get("marked_answer") or "") +
                        "); flaws: " + esc(", ".join(a["iwf_flaws"]) or "none") +
                        ("; critic fired" if a.get("critic_fired") else "") + r"\\[2pt]",
                        r"\textit{" + esc(a["stem"]) + r"}\\[-4pt]", r"\begin{enumerate}[label=\Alph*.,nosep]"]
                tex += [r"\item " + (r"\textbf{" + esc(o) + "}" if "ABCD"[k] == a.get("marked_answer") else esc(o))
                        for k, o in enumerate(a.get("options", []))]
                tex += [r"\end{enumerate}", r"{\footnotesize Feedback: " + esc(a["feedback"]) + r"}\par\medskip"]
        else:
            md += [f"> {q['stem']}", ">"]
            md += [f"> {'ABCD'[k]}. {o}" + (" ✔" if k == q["answer_index"] else "") for k, o in enumerate(q["options"])]
            md += [""]
            tex += [r"\noindent\textit{" + esc(q["stem"]) + r"}\\[-4pt]", r"\begin{enumerate}[label=\Alph*.,nosep]"]
            tex += [r"\item " + (r"\textbf{" + esc(o) + "}" if k == q["answer_index"] else esc(o))
                    for k, o in enumerate(q["options"])]
            tex += [r"\end{enumerate}"]
            if att:
                a = att[0]
                md += [f"In-loop judge: mean {a['mean']:.1f}, correct options found: {a.get('true_options')}; "
                       f"rule-based flaws: {', '.join(a['iwf_flaws']) or 'none'}", ""]
        flaws = [k for k, v in check(Question.model_validate(q)).items() if v]
        md += [f"Final marked answer: **{'ABCD'[q['answer_index']]}**. Explanation: {q['explanation']}", "",
               f"Frozen evaluator (Qwen): mean {sc.get('mean', '-')}, {scores_txt(sc)}, "
               f"{'passed' if sc.get('passed') else 'failed'}. Rule-based flaws of the final version: "
               f"{', '.join(flaws) or 'none'}.", ""]
        tex += [r"\noindent{\footnotesize Final marked answer: " + "ABCD"[q["answer_index"]] + ". Explanation: " +
                esc(q["explanation"]) + r"\\ Frozen evaluator (Qwen): mean " + esc(str(sc.get("mean", "-"))) + ", " +
                esc(scores_txt(sc)) + ", " + ("passed" if sc.get("passed") else "failed") +
                ". Flaws of the final version: " + esc(", ".join(flaws) or "none") + r".}", r"\end{latin}", r"\medskip"]
    (F / "examples.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    (ROOT / "docs/report_fa/generated/examples.tex").write_text("\n".join(tex) + "\n", encoding="utf-8")
    print(f"{len(EXAMPLES)} examples -> {F / 'examples.md'}")


if __name__ == "__main__":
    main()

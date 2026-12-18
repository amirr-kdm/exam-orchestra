"""Check every reported number against the raw result files, recomputed independently.

Usage: python scripts/check_numbers.py
Recomputes from results/final/<run>/scores.json, exam_*.json, pairwise_results.json and the Gemma rescore:
pooled means and pass rates, pairwise counts, kappa and rule-based flaw counts, and compares them with the
tables in README.md and docs/report_fa/generated/*.tex. Also checks that every run delivered its questions
without errors, that the pooled score file is exactly the union of the runs, that bootstrap CIs match
scripts/bootstrap_ci.py, and that the PDF is newer than its inputs. Exit code 1 on any mismatch.
"""
from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from exam_orchestra.iwf import check  # noqa: E402
from exam_orchestra.schemas import Question  # noqa: E402

F = ROOT / "results" / "final"
SYS = {"exam_multi": "multi-agent (ours)", "exam_multi_iwf": "multi-agent + IWF critic",
       "exam_single_rag": "single agent + RAG", "exam_single": "single agent, no RAG"}
FA_DIG = str.maketrans("۰۱۲۳۴۵۶۷۸۹٫−", "0123456789.-")
problems: list[str] = []
checked = 0


def ok(cond: bool, msg: str) -> None:
    global checked
    checked += 1
    if not cond:
        problems.append(msg)


def readme_row(text: str, first_cell: str, header_start: str) -> list[str] | None:
    """Cells of the README table row that starts with first_cell, in the table whose header starts with header_start."""
    block = text.split(header_start, 1)
    if len(block) < 2:
        return None
    for line in block[1].splitlines()[2:]:
        if not line.startswith("|"):
            break
        cells = [c.strip().strip("*") for c in line.strip("|").split("|")]
        if cells[0] == first_cell:
            return cells
    return None


def main() -> None:
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    runs = sorted(p for p in F.iterdir() if p.is_dir() and p.name.startswith("final") and (p / "scores.json").exists())
    ok(len(runs) >= 1, "no final run found")
    if len(runs) < 2:
        print(f"note: only {[p.name for p in runs]} (the second final run did not complete)")
    union = {}
    for run in runs:
        scores = json.load(open(run / "scores.json", encoding="utf-8"))
        results = {r["system"]: r for r in json.load(open(run / "results.json", encoding="utf-8"))}
        for stem, name in SYS.items():
            qs = json.load(open(run / f"{stem}.json", encoding="utf-8"))
            rows = scores[name]
            ok(len(rows) == len(qs) == results[name]["delivered"], f"{run.name}/{name}: count mismatch")
            ok(not any("error" in r for r in rows), f"{run.name}/{name}: error rows in scores.json")
            ok({r["id"] for r in rows} == {q["id"] for q in qs}, f"{run.name}/{name}: scored ids != exam ids")
            ok(len(qs) >= 25, f"{run.name}/{name}: only {len(qs)} questions")
            union[f"{run.name}/{name}"] = rows
    pooled = json.load(open(F / "final_pooled_scores.json", encoding="utf-8"))
    ok(pooled == union, "final_pooled_scores.json is not the union of the runs' scores.json")

    # main table: README and LaTeX
    tex_final = (ROOT / "docs/report_fa/generated/tab_final.tex").read_text(encoding="utf-8")
    for name in SYS.values():
        rows = [r for k, v in union.items() if k.endswith("/" + name) for r in v]
        mean = lambda k: sum(float(r[k]) for r in rows) / len(rows)  # noqa: E731
        want = [str(len(rows))] + [f"{mean(k):.2f}" for k in ("mean", "grounded", "correct_answer", "clarity",
                                                               "distractor_quality", "bloom_match")]
        want.append(f"{100 * sum(r['passed'] for r in rows) / len(rows):.0f}%")
        final_part = readme.split("### 3. Final run", 1)[-1]
        got = readme_row(final_part, name, "| System | n | mean |")
        ok(got is not None and got[1:9] == want, f"README final-run table, {name}: {got and got[1:9]} != {want}")
        tex_rows = [ln for ln in tex_final.splitlines() if "&" in ln and "سیستم" not in ln]
        nums = [re.findall(r"[\d.]+", ln.translate(FA_DIG).replace("\\textbf", "")) for ln in tex_rows]
        ok(any(n[:8] == [want[0]] + want[1:7] + [want[7].rstrip("%")] for n in nums),
           f"tab_final.tex has no row matching {name} {want}")

    # pooled tables 1 (all frozen-evaluator runs) and 2 (critic ablation), recomputed from the raw files
    old = json.load(open(ROOT / "results/rescore1_rescore_scores.json", encoding="utf-8"))
    pools = {
        "### 1.": {n: [r for k in ("exp30", "exp30c") for r in old[f"{k}/{n}"]] +
                   [r for run in runs for r in union[f"{run.name}/{n}"]]
                   for n in ("multi-agent (ours)", "single agent + RAG", "single agent, no RAG")},
        "### 2.": {n: [r for d in ("abl1", "abl2") for r in json.load(open(ROOT / "results" / d / "scores.json",
                                                                           encoding="utf-8"))[n]] +
                   [r for run in runs for r in union[f"{run.name}/{n}"]]
                   for n in ("multi-agent (ours)", "multi-agent + IWF critic")}}
    for head, pool in pools.items():
        part = readme.split(head, 1)[-1]
        for name, rows in pool.items():
            rows = [r for r in rows if "error" not in r]
            mean = lambda k: sum(float(r[k]) for r in rows) / len(rows)  # noqa: E731
            want = [str(len(rows))] + [f"{mean(k):.2f}" for k in ("mean", "grounded", "correct_answer", "clarity",
                                                                   "distractor_quality", "bloom_match")]
            want.append(f"{100 * sum(r['passed'] for r in rows) / len(rows):.0f}%")
            got = readme_row(part, name, "| System | n | mean |")
            ok(got is not None and got[1:9] == want, f"README pooled table {head} {name}: {got and got[1:9]} != {want}")

    # bootstrap CI as printed by scripts/bootstrap_ci.py
    out = subprocess.run([sys.executable, str(ROOT / "scripts/bootstrap_ci.py"), str(F / "final_pooled_scores.json")],
                         capture_output=True, text=True, check=True).stdout
    for line in out.splitlines():
        m = re.match(r"mean: multi-agent \(ours\) - (.+?) = ([+-][\d.]+)\s+95% CI \[([+-][\d.]+), ([+-][\d.]+)\]", line)
        if m:
            other, d, lo, hi = m.groups()
            want = f"{float(d):+.2f} [{float(lo):+.2f}, {float(hi):+.2f}]"
            final_part = readme.split("### 3. Final run", 1)[-1]
            got = readme_row(final_part, f"multi-agent (ours) − {other}", "| Comparison |")
            if got is None:  # shown the other way round: only the point estimate can be compared
                rev = readme_row(final_part, f"{other} − multi-agent (ours)", "| Comparison |")
                ok(rev is not None and rev[1].split()[0] == f"{-float(d):+.2f}",
                   f"README CI {other} − multi: {rev and rev[1]} vs {-float(d):+.2f}")
                continue
            ok(got[1] == want, f"README CI multi − {other}: {got[1]} != {want}")

    # pairwise
    pw_path = F / "pairwise_final" / "pairwise_results.json"
    if not pw_path.exists():
        pw_path = ROOT / "results" / "pairwise1" / "pairwise_results.json"
    if pw_path.exists():
        pw = json.load(open(pw_path, encoding="utf-8"))
        counts: dict = {}
        for r in pw["rows"]:
            if "result" in r:
                c = counts.setdefault((r["a"], r["b"]), [0, 0, 0])
                c[{"a": 0, "tie": 1, "b": 2}[r["result"]]] += 1
        for (a, b), c in counts.items():
            got = readme_row(readme, SYS[a], "| A | B | slots |")
            rows = [ln for ln in readme.split("| A | B | slots |", 1)[1].splitlines()[2:] if ln.startswith("|")]
            hit = [ln for ln in rows if ln.startswith(f"| {SYS[a]} | {SYS[b]} |")]
            cells = [x.strip() for x in hit[0].strip("|").split("|")] if hit else None
            ok(cells is not None and cells[2:6] == [str(sum(c)), *map(str, c)],
               f"README pairwise {a} vs {b}: {cells and cells[2:6]} != {[sum(c), *c]}")
        ok(not any("error" in r for r in pw["rows"]), f"pairwise: {sum('error' in r for r in pw['rows'])} failed comparisons")

    # evaluator agreement
    g_path = F / "rescore_gemma" / "rescore_scores.json"
    if g_path.exists():
        gem = json.load(open(g_path, encoding="utf-8"))
        A = {(k, r["id"]): r for k, v in union.items() for r in v}
        B = {(k, r["id"]): r for k, v in gem.items() for r in v if "error" not in r}
        keys = sorted(set(A) & set(B))
        x, y = [A[k]["passed"] for k in keys], [B[k]["passed"] for k in keys]
        n = len(keys)
        po = sum(p == q for p, q in zip(x, y)) / n
        px, py = sum(x) / n, sum(y) / n
        pe = px * py + (1 - px) * (1 - py)
        kappa = (po - pe) / (1 - pe)
        ok(f"κ = {kappa:.2f}" in readme, f"README kappa: expected κ = {kappa:.2f}")
        ok(f"The same {n} questions" in readme, f"README: expected 'The same {n} questions'")
        ok(sum("error" in r for v in gem.values() for r in v) == 0, "Gemma rescore has error rows")

    # rule-based flaws
    for stem, name in SYS.items():
        qs = [Question.model_validate(q) for run in runs for q in json.load(open(run / f"{stem}.json", encoding="utf-8"))]
        flaws = [sum(check(q).values()) for q in qs]
        want = [f"{sum(flaws) / len(flaws):.2f}", f"{100 * sum(f < 2 for f in flaws) / len(flaws):.0f}%"]
        got = readme_row(readme, name, "| System | flaws / question |")
        ok(got is not None and got[1:3] == want, f"README IWF table, {name}: {got and got[1:3]} != {want}")

    # single agent + RAG + critic (srag_iwfK reuses the blueprint of finalK)
    sdirs = sorted(d for d in F.glob("srag_iwf*") if (d / "scores.json").exists())
    if sdirs:
        part = readme.split("### 2b.", 1)[-1]
        SRC = "single agent + RAG + IWF critic"
        groups = {SRC: [(d, "exam_single_rag_iwf") for d in sdirs]}
        for stem in ("exam_single_rag", "exam_multi_iwf"):
            groups[SYS[stem]] = [(F / f"final{d.name[-1]}", stem) for d in sdirs]
        for name, src in groups.items():
            rows = [r for d, _ in src for r in json.load(open(d / "scores.json", encoding="utf-8"))[name] if "error" not in r]
            qs = [Question.model_validate(q) for d, stem in src for q in json.load(open(d / f"{stem}.json", encoding="utf-8"))]
            fl = [sum(check(q).values()) for q in qs]
            want = [str(len(rows)), f"{sum(r['mean'] for r in rows) / len(rows):.2f}", f"{sum(fl) / len(fl):.2f}"]
            got = readme_row(part, name, "| System | n | mean |")
            ok(got is not None and [got[1], got[2], got[6]] == want, f"README 2b {name}: {got and [got[1], got[2], got[6]]} != {want}")
            ok(sum("error" in r for d, _ in src for r in json.load(open(d / "scores.json", encoding="utf-8"))[name]) == 0,
               f"2b {name}: error rows")

    # test-wise student: answer positions and "always the longest option", recomputed with tie sharing
    part = readme.split("### 5b.", 1)[-1]
    for stem, name in SYS.items():
        qs = [Question.model_validate(q) for run in runs for q in json.load(open(run / f"{stem}.json", encoding="utf-8"))]
        pos = "/".join(str(sum(q.answer_index == i for q in qs)) for i in range(4))
        lo = 0.0
        for q in qs:
            ls = [len(o) for o in q.options]
            tied = [i for i, v in enumerate(ls) if v == max(ls)]
            lo += (q.answer_index in tied) / len(tied)
        got = readme_row(part, name, "| System | correct letter")
        ok(got is not None and got[1] == pos and got[4].startswith(f"{100 * lo / len(qs):.0f}%"),
           f"README test-wise {name}: {got and (got[1], got[4])} != {pos}, {100 * lo / len(qs):.0f}%")

    # model swap
    sw = F / "swap1"
    if (sw / "results.json").exists():
        part = readme.split("### Model swap", 1)[-1]
        for r in json.load(open(sw / "results.json", encoding="utf-8")):
            got = readme_row(part, r["system"], "| System | delivered |")
            ok(got is not None and got[2] == f"{r['mean_score']:.2f}", f"README swap {r['system']}: {got and got[2]}")

    # freshness
    pdf = ROOT / "docs/report_fa/report.pdf"
    inputs = list((ROOT / "docs/report_fa/generated").glob("*.tex")) + [ROOT / "docs/report_fa/report.tex",
                                                                       ROOT / "docs/report_fa/history.tex"]
    ok(pdf.exists() and all(pdf.stat().st_mtime >= p.stat().st_mtime for p in inputs), "report.pdf is older than its inputs")
    ok((ROOT / "README.md").stat().st_mtime >= (F / "numbers.json").stat().st_mtime, "README.md is older than numbers.json")

    print(f"{checked} checks, {len(problems)} problems")
    for p in problems:
        print(" -", p)
    sys.exit(1 if problems else 0)


if __name__ == "__main__":
    main()

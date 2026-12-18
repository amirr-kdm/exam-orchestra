"""Build every number, table and figure of the README and the Persian report from the saved results.

Usage: python scripts/make_report_assets.py [--results results]
Reads results/final/... (the final experiment) and results/rescore1_rescore_scores.json (earlier runs).
Writes:
  docs/report_fa/generated/*.tex   LaTeX tables and number macros for docs/report_fa/report.tex
  docs/report_fa/figs/*.pdf        figures for the report
  docs/img/*.png                   the same figures for the README
  results/final/numbers.json       every number used, for scripts/check_numbers.py
No LLM and no GPU needed. All bootstrap CIs use 10,000 resamples and seed 0, like scripts/bootstrap_ci.py.
"""
from __future__ import annotations

import argparse
import json
import random
import sys
from collections import defaultdict
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from exam_orchestra.iwf import FLAWS, check  # noqa: E402
from exam_orchestra.schemas import Question  # noqa: E402

SYS = ["multi-agent (ours)", "multi-agent + IWF critic", "single agent + RAG", "single agent, no RAG"]
STEM = {"multi-agent (ours)": "exam_multi", "multi-agent + IWF critic": "exam_multi_iwf",
        "single agent + RAG": "exam_single_rag", "single agent, no RAG": "exam_single"}
FA = {"multi-agent (ours)": "چندعاملی", "multi-agent + IWF critic": "چندعاملی + منتقد",
      "single agent + RAG": r"تک‌عامل + \en{RAG}", "single agent, no RAG": r"تک‌عامل بدون \en{RAG}"}
SHORT = {"exam_multi": "multi-agent (ours)", "exam_multi_iwf": "multi-agent + IWF critic",
         "exam_single_rag": "single agent + RAG", "exam_single": "single agent, no RAG"}
COLOR = {"multi-agent (ours)": "#257de0", "multi-agent + IWF critic": "#f47230",
         "single agent + RAG": "#00b894", "single agent, no RAG": "#f2a600"}
METRICS = ["mean", "grounded", "correct_answer", "clarity", "distractor_quality", "bloom_match"]
MFA = {"mean": "میانگین", "grounded": "مستند", "correct_answer": "درستی جواب", "clarity": "وضوح",
       "distractor_quality": "گزینه‌های غلط", "bloom_match": "تطابق بلوم"}
MEN = {"mean": "mean", "grounded": "grounded", "correct_answer": "correct answer", "clarity": "clarity",
       "distractor_quality": "distractors", "bloom_match": "Bloom match"}
FAD = str.maketrans("0123456789.-+", "۰۱۲۳۴۵۶۷۸۹٫−+")

N_BOOT = 10000
NUM: dict = {}


def fa(x) -> str:
    return str(x).translate(FAD)


def f2(x: float) -> str:
    return f"{x:.2f}"


def boot_mean(x, n=N_BOOT, seed=0):
    rng = random.Random(seed)
    m = sorted(sum(rng.choices(x, k=len(x))) / len(x) for _ in range(n))
    return m[int(0.025 * n)], m[int(0.975 * n)]


def boot_diff(x, y, n=N_BOOT, seed=0):
    """Same procedure as scripts/bootstrap_ci.py (one rng, x then y per resample)."""
    rng = random.Random(seed)
    avg = lambda v: sum(v) / len(v)  # noqa: E731
    d = sorted(avg(rng.choices(x, k=len(x))) - avg(rng.choices(y, k=len(y))) for _ in range(n))
    return avg(x) - avg(y), d[int(0.025 * n)], d[int(0.975 * n)]


def load_json(p):
    return json.load(open(p, encoding="utf-8"))


def pooled(scores: dict) -> dict[str, list[dict]]:
    out: dict[str, list[dict]] = defaultdict(list)
    for key, rows in scores.items():
        out[key.split("/", 1)[1]] += [r for r in rows if "error" not in r]
    return out


def questions(run_dir: Path, system: str) -> list[Question]:
    f = run_dir / f"{STEM[system]}.json"
    return [Question.model_validate(x) for x in load_json(f)] if f.exists() else []


def save(fig, name: str, gen: Path, img: Path):
    fig.savefig(gen.parent / "figs" / f"{name}.pdf", bbox_inches="tight")
    fig.savefig(img / f"{name}.png", dpi=200, bbox_inches="tight")
    plt.close(fig)


def style(ax):
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    for s in ("left", "bottom"):
        ax.spines[s].set_color("#999999")
    ax.tick_params(colors="#444444", labelsize=9)
    ax.yaxis.grid(True, color="#e5e5e5", linewidth=0.8)
    ax.set_axisbelow(True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--results", default=str(ROOT / "results"))
    a = ap.parse_args()
    R = Path(a.results)
    F = R / "final"
    gen = ROOT / "docs" / "report_fa" / "generated"
    img = ROOT / "docs" / "img"
    for d in (gen, gen.parent / "figs", img):
        d.mkdir(parents=True, exist_ok=True)
    runs = sorted(p for p in F.iterdir() if p.is_dir() and p.name.startswith("final") and (p / "scores.json").exists())
    NUM["runs"] = [p.name for p in runs]

    # ---------- main table (Qwen evaluator, pooled over final runs) ----------
    qwen = load_json(F / "final_pooled_scores.json")
    P = pooled(qwen)
    res = {p.name: {r["system"]: r for r in load_json(p / "results.json")} for p in runs}
    tab = {}
    for s in SYS:
        rows = P.get(s, [])
        qs = [q for p in runs for q in questions(p, s)]
        t = {"n": len(rows), "delivered": len(qs)}
        for m in METRICS:
            t[m] = sum(float(r[m]) for r in rows) / len(rows)
        t["pass"] = 100 * sum(r["passed"] for r in rows) / len(rows)
        t["calls"] = [res[p.name][s]["llm_calls"] for p in runs]
        t["seconds"] = [res[p.name][s]["seconds"] for p in runs]
        t["delivered_per_run"] = [res[p.name][s]["delivered"] for p in runs]
        t["topics"] = [res[p.name][s]["topics"] for p in runs]
        t["per_run_mean"] = [res[p.name][s]["mean_score"] for p in runs]
        tab[s] = t
    NUM["final"] = tab

    best = {m: max(tab[s][m] for s in SYS) for m in METRICS + ["pass"]}
    L = [r"\begin{table}[H]\centering\small",
         r"\caption{ارزیاب اصلی (\en{Qwen3.8 27B}، روبریک منجمد)، تجمیع " + fa(len(runs)) +
         r" اجرای نهایی. نمره‌ها ۱ تا ۵؛ بیشترین مقدار هر ستون پررنگ است.}",
         r"\begin{tabular}{lcccccccc}\toprule",
         r"سیستم & $n$ & " + " & ".join(MFA[m] for m in METRICS) + r" & قبولی \\\midrule"]
    for s in SYS:
        t = tab[s]
        cells = [(r"\textbf{%s}" if abs(t[m] - best[m]) < 1e-9 else "%s") % fa(f2(t[m])) for m in METRICS]
        pc = (r"\textbf{%s}" if abs(t["pass"] - best["pass"]) < 1e-9 else "%s") % (fa(f"{t['pass']:.0f}") + "٪")
        L.append(f"{FA[s]} & {fa(t['n'])} & " + " & ".join(cells) + f" & {pc} \\\\")
    L += [r"\bottomrule\end{tabular}\end{table}"]
    (gen / "tab_final.tex").write_text("\n".join(L) + "\n", encoding="utf-8")

    # ---------- CIs ----------
    pairs = [("multi-agent (ours)", "single agent + RAG"), ("multi-agent (ours)", "single agent, no RAG"),
             ("multi-agent + IWF critic", "single agent + RAG"), ("multi-agent + IWF critic", "single agent, no RAG"),
             ("multi-agent + IWF critic", "multi-agent (ours)"), ("single agent + RAG", "single agent, no RAG")]
    ci = {}
    for x, y in pairs:
        for m in METRICS:
            ci[f"{x} - {y} | {m}"] = boot_diff([float(r[m]) for r in P[x]], [float(r[m]) for r in P[y]])
    NUM["ci"] = {k: list(v) for k, v in ci.items()}
    L = [r"\begin{table}[H]\centering\small",
         r"\caption{اختلاف میانگین‌ها با فاصلهٔ اطمینان ۹۵٪ بوت‌استرپ (۱۰٬۰۰۰ بار). فاصله‌ای که صفر را در بر ندارد پررنگ است (اختلاف معنی‌دار).}",
         r"\resizebox{\linewidth}{!}{\begin{tabular}{lcccc}\toprule",
         r"مقایسه & " + " & ".join(MFA[m] for m in ["mean", "grounded", "correct_answer", "distractor_quality"]) + r" \\\midrule"]
    for x, y in pairs:
        cells = []
        for m in ["mean", "grounded", "correct_answer", "distractor_quality"]:
            d, lo, hi = ci[f"{x} - {y} | {m}"]
            txt = r"\lr{%+.2f [%+.2f, %+.2f]}" % (d, lo, hi)
            cells.append(r"\textbf{%s}" % txt if lo > 0 or hi < 0 else txt)
        L.append(f"{FA[x]} − {FA[y]} & " + " & ".join(cells) + r" \\")
    L += [r"\bottomrule\end{tabular}}\end{table}"]
    (gen / "tab_ci.tex").write_text("\n".join(L) + "\n", encoding="utf-8")

    # ---------- extended pools: every run scored by the same frozen Qwen evaluator ----------
    old_sc = load_json(R / "rescore1_rescore_scores.json")
    M_, MC_, R_, NR_ = SYS
    ext = {s: [r for k in ("exp30", "exp30c") for r in old_sc[f"{k}/{s}"] if "error" not in r]
           + [r for p in runs for r in load_json(p / "scores.json")[s] if "error" not in r] for s in (M_, R_, NR_)}
    crit_runs = [R / "abl1", R / "abl2"] + list(runs)
    crit = {s: [r for p in crit_runs for r in load_json(p / "scores.json")[s] if "error" not in r] for s in (M_, MC_)}
    crit_q = {s: [q for p in crit_runs for q in questions(p, s)] for s in (M_, MC_)}
    NUM["ext"] = {"runs": ["exp30", "exp30c"] + [p.name for p in runs],
                  "table": {s: {**{m: sum(float(r[m]) for r in v) / len(v) for m in METRICS}, "n": len(v),
                                "pass": 100 * sum(r["passed"] for r in v) / len(v)} for s, v in ext.items()},
                  "ci": {f"{x} - {y} | {m}": list(boot_diff([float(r[m]) for r in ext[x]], [float(r[m]) for r in ext[y]]))
                         for x, y in ((M_, R_), (M_, NR_), (R_, NR_)) for m in METRICS}}
    cflaws = {s: [sum(check(q).values()) for q in v] for s, v in crit_q.items()}
    NUM["crit"] = {"runs": [p.name for p in crit_runs],
                   "table": {s: {**{m: sum(float(r[m]) for r in v) / len(v) for m in METRICS}, "n": len(v),
                                 "pass": 100 * sum(r["passed"] for r in v) / len(v),
                                 "flaws": sum(cflaws[s]) / len(cflaws[s]),
                                 "acceptable": 100 * sum(f < 2 for f in cflaws[s]) / len(cflaws[s])} for s, v in crit.items()},
                   "ci": {f"{MC_} - {M_} | {m}": list(boot_diff([float(r[m]) for r in crit[MC_]], [float(r[m]) for r in crit[M_]]))
                          for m in METRICS},
                   "flaws_ci": list(boot_diff(cflaws[MC_], cflaws[M_]))}

    def pooled_tex(name, caption, table, systems, cis):
        L = [r"\begin{table}[H]\centering\small", r"\caption{" + caption + "}",
             r"\begin{tabular}{lcccccccc}\toprule",
             r"سیستم & $n$ & " + " & ".join(MFA[m] for m in METRICS) + r" & قبولی \\\midrule"]
        for s in systems:
            t = table[s]
            L.append(f"{FA[s]} & {fa(t['n'])} & " + " & ".join(fa(f2(t[m])) for m in METRICS) + f" & {fa(round(t['pass']))}٪ \\\\")
        L += [r"\bottomrule\end{tabular}\end{table}"]
        L += [r"\begin{table}[H]\centering\small\caption{اختلاف‌ها با فاصلهٔ اطمینان ۹۵٪ (پررنگ = معنی‌دار).}",
              r"\begin{tabular}{l" + "c" * len(cis) + r"}\toprule معیار & " +
              " & ".join(r"\begin{tabular}{@{}c@{}}" + FA[x] + r"\\ − " + FA[y] + r"\end{tabular}" for x, y in cis) + r" \\\midrule"]
        for m in METRICS:
            cells = []
            for x, y in cis:
                d, lo, hi = NUMS_CI[f"{x} - {y} | {m}"]
                txt = r"\lr{%+.2f [%+.2f, %+.2f]}" % (d, lo, hi)
                cells.append(r"\textbf{%s}" % txt if lo > 0 or hi < 0 else txt)
            L.append(f"{MFA[m]} & " + " & ".join(cells) + r" \\")
        L += [r"\bottomrule\end{tabular}\end{table}"]
        (gen / name).write_text("\n".join(L) + "\n", encoding="utf-8")

    NUMS_CI = NUM["ext"]["ci"]
    pooled_tex("tab_ext.tex", r"همهٔ اجراهایی که با ارزیاب منجمد نمره گرفته‌اند (\en{" + ", ".join(NUM["ext"]["runs"]) +
               r"}). کد سیستم بین این اجراها کمی بهتر شده (داور)، ولی خط‌کش یکی است.", NUM["ext"]["table"],
               (M_, R_, NR_), ((M_, R_), (M_, NR_), (R_, NR_)))
    NUMS_CI = NUM["crit"]["ci"]
    pooled_tex("tab_crit.tex", r"آزمایش حذف منتقد: سیستم چندعاملی با و بدون منتقد روی یک نقشهٔ مشترک در هر اجرا (\en{" +
               ", ".join(NUM["crit"]["runs"]) + r"}).", NUM["crit"]["table"], (M_, MC_), ((MC_, M_),))
    with open(gen / "tab_crit.tex", "a", encoding="utf-8") as fh:
        t = NUM["crit"]["table"]
        fh.write(r"\noindent خطای نگارشی در هر سؤال: " + f"{FA[M_]} {fa(f2(t[M_]['flaws']))}، {FA[MC_]} {fa(f2(t[MC_]['flaws']))}" +
                 r"؛ اختلاف \lr{%+.2f [%+.2f, %+.2f]}. " % tuple(NUM["crit"]["flaws_ci"]) +
                 f"سؤال‌های قابل قبول (کمتر از ۲ خطا): {fa(round(t[M_]['acceptable']))}٪ در برابر {fa(round(t[MC_]['acceptable']))}٪." + "\\par\n")

    # figure: scores with CI
    fig, ax = plt.subplots(figsize=(9, 3.6))
    ms = METRICS
    w = 0.2
    for i, s in enumerate(SYS):
        vals = [tab[s][m] for m in ms]
        cis = [boot_mean([float(r[m]) for r in P[s]]) for m in ms]
        xs = [j + (i - 1.5) * w for j in range(len(ms))]
        ax.bar(xs, [v - 1 for v in vals], w * 0.9, bottom=1, color=COLOR[s], label=s, edgecolor="white", linewidth=1)
        ax.errorbar(xs, vals, yerr=[[v - c[0] for v, c in zip(vals, cis)], [c[1] - v for v, c in zip(vals, cis)]],
                    fmt="none", ecolor="#333333", elinewidth=1, capsize=2)
    ax.set_xticks(range(len(ms)), [MEN[m] for m in ms])
    ax.set_ylim(3, 5.05)
    ax.set_ylabel("score (1-5), axis from 3", fontsize=9)
    style(ax)
    ax.legend(ncol=4, fontsize=8, frameon=False, loc="upper center", bbox_to_anchor=(0.5, 1.15))
    save(fig, "scores", gen, img)

    # figure: run-to-run (frozen Qwen evaluator in every run)
    old = load_json(R / "rescore1_rescore_scores.json")
    series = {}
    labels = []
    for run_name, sc in [("exp30", old), ("exp30c", old)] + [(p.name, load_json(p / "scores.json")) for p in runs]:
        labels.append(run_name)
        for s in SYS:
            key = f"{run_name}/{s}" if run_name.startswith("exp") else s
            rows = [r for r in sc.get(key, []) if "error" not in r]
            series.setdefault(s, []).append(sum(r["mean"] for r in rows) / len(rows) if rows else None)
    NUM["per_run"] = {"labels": labels, "series": series}
    fig, ax = plt.subplots(figsize=(7, 3.2))
    for s in SYS:
        xs = [i for i, v in enumerate(series[s]) if v is not None]
        ys = [v for v in series[s] if v is not None]
        ax.plot(xs, ys, marker="o", markersize=6, linewidth=2, color=COLOR[s], label=s)
    ax.set_xticks(range(len(labels)), labels)
    ax.set_ylabel("mean score (frozen evaluator)", fontsize=9)
    style(ax)
    ax.legend(fontsize=8, frameon=False, ncol=2, loc="lower center", bbox_to_anchor=(0.5, 1.0))
    save(fig, "runs", gen, img)

    # ---------- pairwise ----------
    pwp = F / "pairwise_final" / "pairwise_results.json"
    if pwp.exists():
        NUM["pairwise_source"] = " + ".join(sorted({r["run"] for r in load_json(pwp)["rows"]}))
    else:  # GPU lost before the final pairwise run: use the earlier one (exp30 + exp30c)
        pwp = R / "pairwise1" / "pairwise_results.json"
        NUM["pairwise_source"] = "exp30 + exp30c"
    pw = load_json(pwp)
    NUM["pairwise"] = pw["summary"]
    L = [r"\begin{table}[H]\centering\small",
         r"\caption{مقایسهٔ دوبه‌دو با ارزیاب \en{Qwen} روی خانه‌های مشترک نقشه (اجراهای \en{" + NUM["pairwise_source"] + r"}). برد یعنی برنده در هر دو ترتیب. آخرین ستون (نرخ برد منهای نرخ باخت) با فاصلهٔ اطمینان ۹۵٪.}",
         r"\begin{tabular}{llccccc}\toprule الف & ب & خانه‌ها & برد الف & مساوی & برد ب & خالص \\\midrule"]
    for r in pw["summary"]:
        txt = r"\lr{%+.2f [%+.2f, %+.2f]}" % (r["net"], r["ci"][0], r["ci"][1])
        if r["ci"][0] > 0 or r["ci"][1] < 0:
            txt = r"\textbf{%s}" % txt
        L.append(f"{FA[SHORT[r['a']]]} & {FA[SHORT[r['b']]]} & {fa(r['n'])} & {fa(r['a_wins'])} & {fa(r['ties'])} & "
                 f"{fa(r['b_wins'])} & {txt} \\\\")
    errs = sum("error" in x for x in pw["rows"])
    NUM["pairwise_errors"] = errs
    L += [r"\bottomrule\end{tabular}\end{table}"]
    (gen / "tab_pairwise.tex").write_text("\n".join(L) + "\n", encoding="utf-8")
    fig, ax = plt.subplots(figsize=(8, 0.6 + 0.55 * len(pw["summary"])))
    for i, r in enumerate(pw["summary"]):
        n = r["n"]
        parts = [(r["a_wins"] / n, "#257de0", "A wins"), (r["ties"] / n, "#c9c9c9", "tie"),
                 (r["b_wins"] / n, "#f47230", "B wins")]
        left = 0
        for v, c, lab in parts:
            ax.barh(i, v, left=left, color=c, edgecolor="white", linewidth=2, label=lab if i == 0 else None)
            if v >= 0.06:
                ax.text(left + v / 2, i, f"{v * 100:.0f}%", ha="center", va="center", fontsize=8, color="#191919")
            left += v
    ax.set_yticks(range(len(pw["summary"])), [f"A: {SHORT[r['a']]}\nB: {SHORT[r['b']]}" for r in pw["summary"]], fontsize=8)
    ax.invert_yaxis()
    ax.set_xlim(0, 1)
    ax.xaxis.set_major_formatter(matplotlib.ticker.PercentFormatter(1.0))
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.legend(ncol=3, fontsize=8, frameon=False, loc="lower center", bbox_to_anchor=(0.5, 1.0))
    save(fig, "pairwise", gen, img)

    # ---------- IWF ----------
    iwf = load_json(F / "iwf" / "iwf_results.json")["summary"]
    counts = {s: [sum(check(q).values()) for p in runs for q in questions(p, s)] for s in SYS}
    NUM["iwf"] = {s: {"n": iwf[s]["n"], "mean_flaws": iwf[s]["mean_flaws"], "acceptable_pct": iwf[s]["acceptable_pct"],
                      "per_flaw_pct": iwf[s]["per_flaw_pct"]} for s in SYS}
    NUM["iwf_ci"] = {f"{x} - {y}": list(boot_diff(counts[x], counts[y]))
                     for x, y in [("multi-agent + IWF critic", "multi-agent (ours)"),
                                  ("multi-agent + IWF critic", "single agent + RAG"),
                                  ("multi-agent + IWF critic", "single agent, no RAG"),
                                  ("multi-agent (ours)", "single agent + RAG"),
                                  ("multi-agent (ours)", "single agent, no RAG")]}
    shown = [f for f in FLAWS if any(iwf[s]["per_flaw_pct"][f] > 0 for s in SYS)]
    L = [r"\begin{table}[H]\centering\small",
         r"\caption{خطاهای نگارشی قاعده‌محور. «قابل قبول» یعنی کمتر از ۲ خطا. ستون‌های خطا درصد سؤال‌هایی‌اند که آن خطا را دارند.}",
         r"\resizebox{\linewidth}{!}{\begin{tabular}{l" + "c" * (3 + len(shown)) + r"}\toprule",
         r"سیستم & خطا در هر سؤال & قابل قبول & $n$ & " + " & ".join(r"\rotatebox{70}{\en{%s}}" % f.replace("_", " ") for f in shown) + r" \\\midrule"]
    for s in SYS:
        r = iwf[s]
        L.append(f"{FA[s]} & {fa(f2(r['mean_flaws']))} & {fa(round(r['acceptable_pct']))}٪ & {fa(r['n'])} & " +
                 " & ".join(fa(round(r["per_flaw_pct"][f])) for f in shown) + r" \\")
    L += [r"\bottomrule\end{tabular}}\end{table}"]
    lines = []
    for k, (d, lo, hi) in NUM["iwf_ci"].items():
        x, y = k.split(" - ")
        lines.append(f"{FA[x]} − {FA[y]}: " + r"\lr{%+.2f [%+.2f, %+.2f]}" % (d, lo, hi))
    L.append(r"\noindent اختلاف میانگین تعداد خطا در هر سؤال (فاصلهٔ اطمینان ۹۵٪؛ منفی یعنی خطای کمتر برای اولی):\\" +
             r"\\".join(lines) + "\n")
    (gen / "tab_iwf.tex").write_text("\n".join(L) + "\n", encoding="utf-8")
    fig, ax = plt.subplots(figsize=(9, 3.4))
    w = 0.2
    for i, s in enumerate(SYS):
        xs = [j + (i - 1.5) * w for j in range(len(shown))]
        ax.bar(xs, [iwf[s]["per_flaw_pct"][f] for f in shown], w * 0.9, color=COLOR[s], label=s, edgecolor="white")
    ax.set_xticks(range(len(shown)), [f.replace("_", "\n") for f in shown], fontsize=8)
    ax.set_ylabel("% of questions with the flaw", fontsize=9)
    style(ax)
    ax.legend(ncol=4, fontsize=8, frameon=False, loc="upper center", bbox_to_anchor=(0.5, 1.15))
    save(fig, "iwf", gen, img)

    # ---------- revision rounds ----------
    rounds = {}
    for tname in ("multi", "multi_iwf"):
        by_round = defaultdict(lambda: {"m": [], "f": []})
        revised = better = worse = fired_q = fired_att = 0
        accepted = rejected = errors = 0
        for p in runs:
            for row in load_json(p / f"trace_{tname}.json"):
                accepted += row["status"] == "accepted"
                rejected += row["status"] == "rejected"
                errors += row["status"] == "error"
                att = [x for x in row.get("attempts", []) if "iwf_flaws" in x]
                fired = sum(x.get("critic_fired", False) for x in att)
                fired_att += fired
                fired_q += fired > 0
                for x in att:
                    by_round[x["revision"]]["m"].append(x["mean"])
                    by_round[x["revision"]]["f"].append(len(x["iwf_flaws"]))
                if len(att) > 1:
                    revised += 1
                    d = len(att[-1]["iwf_flaws"]) - len(att[0]["iwf_flaws"])
                    better += d < 0
                    worse += d > 0
        rounds[tname] = {"by_round": {k: {"attempts": len(v["f"]), "judge_mean": sum(v["m"]) / len(v["m"]),
                                          "flaws": sum(v["f"]) / len(v["f"])} for k, v in sorted(by_round.items())},
                         "revised": revised, "fewer_flaws": better, "more_flaws": worse,
                         "critic_fired_questions": fired_q, "critic_fired_attempts": fired_att,
                         "accepted": accepted, "rejected": rejected, "errors": errors}
    NUM["rounds"] = rounds
    L = [r"\begin{table}[H]\centering\small",
         r"\caption{کیفیت در هر دور بازنویسی (از ردگیری‌ها). میانگین داور داخل سیستم و تعداد خطای نگارشی در هر تلاش.}",
         r"\begin{tabular}{llccc}\toprule سیستم & دور & تلاش‌ها & میانگین داور & خطا در هر تلاش \\\midrule"]
    for tname, s in (("multi", "multi-agent (ours)"), ("multi_iwf", "multi-agent + IWF critic")):
        for k, v in rounds[tname]["by_round"].items():
            L.append(f"{FA[s]} & {fa(k)} & {fa(v['attempts'])} & {fa(f2(v['judge_mean']))} & {fa(f2(v['flaws']))} \\\\")
        L.append(r"\midrule")
    L[-1] = r"\bottomrule\end{tabular}\end{table}"
    for tname, s in (("multi", "multi-agent (ours)"), ("multi_iwf", "multi-agent + IWF critic")):
        r = rounds[tname]
        L.append(f"\\noindent {FA[s]}: {fa(r['accepted'])} سؤال قبول، {fa(r['rejected'])} رد نهایی، {fa(r['errors'])} خطای اجرا؛ "
                 f"{fa(r['revised'])} سؤال دست‌کم یک بار بازنویسی شد؛ در {fa(r['fewer_flaws'])} مورد خطای نگارشی کمتر شد و در {fa(r['more_flaws'])} مورد بیشتر."
                 + (f" منتقد در {fa(r['critic_fired_attempts'])} تلاش ({fa(r['critic_fired_questions'])} سؤال) سؤال را برگرداند." if tname == "multi_iwf" else "") + r"\par")
    (gen / "tab_rounds.tex").write_text("\n".join(L) + "\n", encoding="utf-8")

    # ---------- evaluator agreement ----------
    agree_md = (F / "analysis_agreement.txt")
    gem_path = F / "rescore_gemma" / "rescore_scores.json"
    if gem_path.exists():
        sys.path.insert(0, str(ROOT / "scripts"))
        from evaluator_agreement import METRICS as AM, kappa, load  # noqa: E402
        from human_eval import spearman  # noqa: E402
        A, B = load(F / "final_pooled_scores.json"), load(gem_path)
        keys = sorted(set(A) & set(B))
        ag = {"n": len(keys), "metrics": {}}
        for m in AM:
            x, y = [float(A[k][m]) for k in keys], [float(B[k][m]) for k in keys]
            ag["metrics"][m] = {"rho": spearman(x, y), "exact": 100 * sum(abs(p - q) < 1e-9 for p, q in zip(x, y)) / len(x),
                                "within1": 100 * sum(abs(p - q) <= 1 for p, q in zip(x, y)) / len(x),
                                "mean_qwen": sum(x) / len(x), "mean_gemma": sum(y) / len(y)}
        ag["pass_agree"] = 100 * sum(A[k]["passed"] == B[k]["passed"] for k in keys) / len(keys)
        ag["kappa"] = kappa([A[k]["passed"] for k in keys], [B[k]["passed"] for k in keys])
        sysm = defaultdict(lambda: ([], []))
        for k in keys:
            s = k[0].split("/", 1)[1]
            sysm[s][0].append(A[k]["mean"])
            sysm[s][1].append(B[k]["mean"])
        ag["systems"] = {s: {"qwen": sum(v[0]) / len(v[0]), "gemma": sum(v[1]) / len(v[1]),
                             "gemma_pass": 100 * sum(B[k]["passed"] for k in keys if k[0].endswith(s)) / max(1, sum(k[0].endswith(s) for k in keys))}
                         for s, v in sysm.items()}
        GP = pooled(load_json(gem_path))
        ag["gemma_ci"] = {f"{x} - {y}": list(boot_diff([r["mean"] for r in GP[x]], [r["mean"] for r in GP[y]]))
                          for x, y in pairs if x in GP and y in GP}
        NUM["agreement"] = ag
        L = [r"\begin{table}[H]\centering\small",
             r"\caption{توافق دو ارزیاب (\en{Qwen} و \en{Gemma}) روی " + fa(len(keys)) + r" سؤال مشترک. $\rho$ همبستگی رتبه‌ای اسپیرمن است.}",
             r"\begin{tabular}{lccccc}\toprule معیار & $\rho$ & یکسان & حداکثر ۱ اختلاف & میانگین \en{Qwen} & میانگین \en{Gemma} \\\midrule"]
        for m in AM:
            v = ag["metrics"][m]
            rho = "—" if v["rho"] is None else fa(f2(v["rho"]))
            L.append(f"{MFA[m]} & {rho} & {fa(round(v['exact']))}٪ & {fa(round(v['within1']))}٪ & {fa(f2(v['mean_qwen']))} & {fa(f2(v['mean_gemma']))} \\\\")
        L += [r"\bottomrule\end{tabular}\end{table}",
              r"\noindent توافق روی قبول/رد: " + fa(round(ag["pass_agree"])) + r"٪، کاپای کوهن = " +
              (fa(f2(ag["kappa"])) if ag["kappa"] is not None else "—") + r".\par",
              r"\begin{table}[H]\centering\small\caption{میانگین هر سیستم از نگاه دو ارزیاب.}",
              r"\begin{tabular}{lccc}\toprule سیستم & \en{Qwen} & \en{Gemma} & قبولی \en{Gemma} \\\midrule"]
        for s in SYS:
            if s in ag["systems"]:
                v = ag["systems"][s]
                L.append(f"{FA[s]} & {fa(f2(v['qwen']))} & {fa(f2(v['gemma']))} & {fa(round(v['gemma_pass']))}٪ \\\\")
        L += [r"\bottomrule\end{tabular}\end{table}"]
        L.append(r"\noindent اختلاف‌ها از نگاه \en{Gemma} (میانگین، فاصلهٔ اطمینان ۹۵٪):\\" + r"\\".join(
            f"{FA[k.split(' - ')[0]]} − {FA[k.split(' - ')[1]]}: " + r"\lr{%+.2f [%+.2f, %+.2f]}" % tuple(v)
            for k, v in ag["gemma_ci"].items()) + "\n")
        (gen / "tab_agree.tex").write_text("\n".join(L) + "\n", encoding="utf-8")
        fig, ax = plt.subplots(figsize=(6.5, 3.2))
        w = 0.36
        ss = [s for s in SYS if s in ag["systems"]]
        ax.bar([i - w / 2 for i in range(len(ss))], [ag["systems"][s]["qwen"] - 3 for s in ss], w * 0.95, bottom=3,
               color="#6a4ce2", label="Qwen3.8 27B (main)", edgecolor="white")
        ax.bar([i + w / 2 for i in range(len(ss))], [ag["systems"][s]["gemma"] - 3 for s in ss], w * 0.95, bottom=3,
               color="#00b894", label="Gemma 4 26B (second)", edgecolor="white")
        ax.set_xticks(range(len(ss)), [s.replace(" + ", "\n+ ").replace(", ", ",\n") for s in ss], fontsize=8)
        ax.set_ylim(3, 5.05)
        ax.set_ylabel("mean score, axis from 3", fontsize=9)
        style(ax)
        ax.legend(fontsize=8, frameon=False, ncol=2, loc="lower center", bbox_to_anchor=(0.5, 1.0))
        save(fig, "agreement", gen, img)
    else:
        (gen / "tab_agree.tex").write_text("(اجرا نشد)\n", encoding="utf-8")

    # ---------- test-wise student: can the answer be guessed without reading the question? ----------
    from exam_orchestra.iwf import shuffle_options, _words as iwords

    def guess_rates(qs):
        """Accuracy of three test-wise strategies; ties share the credit, so position never breaks a tie."""
        def frac(scores, k):
            best = max(scores)
            tied = [i for i, v in enumerate(scores) if v == best]
            return (k in tied) / len(tied)
        pos = [q.answer_index for q in qs]
        longest = [frac([len(o) for o in q.options], q.answer_index) for q in qs]
        conv = [frac([sum(len(iwords(q.options[i]) & iwords(q.options[j])) for j in range(4) if j != i) for i in range(4)],
                     q.answer_index) for q in qs]
        common = max(range(4), key=pos.count)
        return {"n": len(qs), "positions": [pos.count(i) for i in range(4)], "most_common_letter": "ABCD"[common],
                "letter": [float(p == common) for p in pos], "longest": longest, "convergence": conv}

    tw = {}
    for s in SYS:
        qs = [q for p in runs for q in questions(p, s)]
        g, gs = guess_rates(qs), guess_rates([shuffle_options(q) for q in qs])
        tw[s] = {"n": g["n"], "positions": g["positions"], "positions_shuffled": gs["positions"],
                 "most_common_letter": g["most_common_letter"]}
        for k in ("letter", "longest", "convergence"):
            v = g[k]
            tw[s][k] = [100 * sum(v) / len(v)] + [100 * x for x in boot_mean(v)]
        # after shuffling, the same strategy: always the letter that was most common before
        v = [float(p == "ABCD".index(g["most_common_letter"])) for p in (q.answer_index for q in
                                                                          [shuffle_options(q) for q in qs])]
        tw[s]["letter_shuffled"] = [100 * sum(v) / len(v)] + [100 * x for x in boot_mean(v)]
    NUM["testwise"] = tw
    L = [r"\begin{table}[H]\centering\small",
         r"\caption{دانشجوی زرنگ: درصد جواب درست اگر بدون خواندن سؤال فقط از ظاهر گزینه‌ها انتخاب کند (شانس تصادفی ۲۵٪)، "
         r"با فاصلهٔ اطمینان ۹۵٪. «همیشه یک حرف» یعنی همیشه پرتکرارترین جای جواب آن سیستم. در حالت تساوی، امتیاز تقسیم می‌شود.}",
         r"\begin{tabular}{lcccccc}\toprule سیستم & جای جواب \en{A/B/C/D} & همیشه یک حرف & بعد از بُر زدن & بلندترین گزینه & بیشترین اشتراک \\\midrule"]
    ci_ = lambda v: fa(round(v[0])) + r"٪ {\scriptsize\lr{[" + f"{v[1]:.0f}, {v[2]:.0f}" + "]}}"  # noqa: E731
    for s in SYS:
        t = tw[s]
        L.append(f"{FA[s]} & \\lr{{{'/'.join(str(x) for x in t['positions'])}}} & {ci_(t['letter'])} & {ci_(t['letter_shuffled'])} & "
                 f"{ci_(t['longest'])} & {ci_(t['convergence'])} \\\\")
    L += [r"\bottomrule\end{tabular}\end{table}"]
    (gen / "tab_testwise.tex").write_text("\n".join(L) + "\n", encoding="utf-8")
    fig, ax = plt.subplots(figsize=(8.5, 3.0))
    labels, xs = [], []
    for k, s in enumerate(SYS):
        for j, (key, tag) in enumerate((("positions", "as written"), ("positions_shuffled", "shuffled"))):
            x = k * 2.6 + j * 1.1
            xs.append(x)
            labels.append(tag)
            bottom = 0
            n_ = tw[s]["n"]
            for i, col in enumerate(("#257de0", "#f47230", "#00b894", "#f2a600")):
                h = 100 * tw[s][key][i] / n_
                ax.bar(x, h, bottom=bottom, color=col, width=0.9, edgecolor="white", linewidth=2,
                       label="ABCD"[i] if k == 0 and j == 0 else None)
                bottom += h
    ax.axhline(25, color="#444444", linewidth=0.8, linestyle=":")
    ax.set_xticks(xs)
    ax.set_xticklabels(labels, fontsize=7)
    for k, s in enumerate(SYS):  # system name under its pair of bars
        ax.text(k * 2.6 + 0.55, -16, s, ha="center", va="top", fontsize=8, color="#222222", clip_on=False)
    ax.set_ylabel("% of questions, by correct letter", fontsize=8)
    style(ax)
    ax.legend(fontsize=8, frameon=False, ncol=4, loc="lower center", bbox_to_anchor=(0.5, 1.0))
    save(fig, "positions", gen, img)

    # ---------- single agent + RAG + critic (no LLM judge), on the blueprints of the final runs ----------
    sr_dirs = sorted(p for p in F.iterdir() if p.is_dir() and p.name.startswith("srag_iwf") and (p / "scores.json").exists())
    if sr_dirs:
        SRC = "single agent + RAG + IWF critic"
        sq = {SRC: [Question.model_validate(x) for d in sr_dirs for x in load_json(d / "exam_single_rag_iwf.json")]}
        sscore = {SRC: [r for d in sr_dirs for r in load_json(d / "scores.json")[SRC] if "error" not in r]}
        like = [runs[int(d.name[-1]) - 1] for d in sr_dirs]  # srag_iwfK reuses the blueprint of finalK
        for s_ in (R_, MC_):
            sq[s_] = [q for p in like for q in questions(p, s_)]
            sscore[s_] = [r for p in like for r in load_json(p / "scores.json")[s_] if "error" not in r]
        srt = {}
        for s_ in (R_, SRC, MC_):
            fl = [sum(check(q).values()) for q in sq[s_]]
            rows = sscore[s_]
            calls = ([load_json(d / "results.json")[0]["llm_calls"] for d in sr_dirs] if s_ == SRC
                     else [res[p.name][s_]["llm_calls"] for p in like])
            srt[s_] = {"n": len(rows), "mean": sum(r["mean"] for r in rows) / len(rows),
                       "grounded": sum(r["grounded"] for r in rows) / len(rows),
                       "correct_answer": sum(r["correct_answer"] for r in rows) / len(rows),
                       "pass": 100 * sum(r["passed"] for r in rows) / len(rows),
                       "flaws": sum(fl) / len(fl), "acceptable": 100 * sum(x < 2 for x in fl) / len(fl),
                       "calls": sum(calls) / len(calls), "_fl": fl}
        sci = {}
        for x, y in ((SRC, R_), (MC_, SRC)):
            for m in ("mean", "grounded", "correct_answer"):
                sci[f"{x} - {y} | {m}"] = list(boot_diff([float(r[m]) for r in sscore[x]], [float(r[m]) for r in sscore[y]]))
            sci[f"{x} - {y} | flaws"] = list(boot_diff(srt[x]["_fl"], srt[y]["_fl"]))
        for v in srt.values():
            v.pop("_fl")
        NUM["srag"] = {"runs": [d.name for d in sr_dirs], "like": [p.name for p in like], "table": srt, "ci": sci}
        FA_ = {**FA, SRC: r"تک‌عامل + \en{RAG} + منتقد"}
        L = [r"\begin{table}[H]\centering\small",
             r"\caption{آیا اثر منتقد به حلقهٔ چندعاملی نیاز دارد؟ تک‌عامل + \en{RAG} + منتقد (بدون داور) روی همان نقشه‌های "
             r"\en{" + " + ".join(p.name for p in like) + r"}، با همان ارزیاب منجمد.}",
             r"\begin{tabular}{lccccccc}\toprule سیستم & $n$ & میانگین & مستند & درستی جواب & قبولی & خطای نگارشی & درخواست‌ها \\\midrule"]
        for s_ in (R_, SRC, MC_):
            t = srt[s_]
            L.append(f"{FA_[s_]} & {fa(t['n'])} & {fa(f2(t['mean']))} & {fa(f2(t['grounded']))} & {fa(f2(t['correct_answer']))} & "
                     f"{fa(round(t['pass']))}٪ & {fa(f2(t['flaws']))} & {fa(round(t['calls']))} \\\\")
        L += [r"\bottomrule\end{tabular}\end{table}",
              r"\noindent اختلاف‌ها (فاصلهٔ اطمینان ۹۵٪):\\" + r"\\".join(
                  f"{FA_[k.split(' - ')[0]]} − {FA_[k.split(' - ')[1].split(' | ')[0]]}، {k.split(' | ')[1]}: "
                  .replace("mean", "میانگین").replace("grounded", "مستند").replace("correct_answer", "درستی جواب")
                  .replace("flaws", "خطای نگارشی")
                  + r"\lr{%+.2f [%+.2f, %+.2f]}" % tuple(v) for k, v in sci.items()) + "\n"]
        (gen / "tab_srag.tex").write_text("\n".join(L) + "\n", encoding="utf-8")
    else:
        (gen / "tab_srag.tex").write_text("اجرا نشد.\n", encoding="utf-8")

    # ---------- swap ----------
    sw = F / "swap1"
    if (sw / "results.json").exists():
        sr = load_json(sw / "results.json")
        for r in sr:  # rule-based flaws of the Qwen-written questions
            fl = [sum(check(q).values()) for q in questions(sw, r["system"])]
            r["flaws"] = sum(fl) / len(fl)
            r["acceptable"] = 100 * sum(x < 2 for x in fl) / len(fl)
        NUM["swap"] = sr
        L = [r"\begin{table}[H]\centering\small",
             r"\caption{جابه‌جایی مدل‌ها: همهٔ عامل‌ها \en{Qwen3.8 27B} و ارزیاب \en{Gemma 4 26B}؛ یک اجرای ۳۰ سؤالی.}",
             r"\begin{tabular}{lcccccccc}\toprule سیستم & تحویل & میانگین & مستند & درستی جواب & گزینه‌های غلط & قبولی & خطای نگارشی & قابل قبول \\\midrule"]
        for r in sr:
            L.append(f"{FA[r['system']]} & {fa(r['delivered'])} & {fa(f2(r['mean_score']))} & {fa(f2(r['grounded']))} & "
                     f"{fa(f2(r['correct_answer']))} & {fa(f2(r['distractors']))} & {fa(round(100 * r['pass_rate']))}٪ & "
                     f"{fa(f2(r['flaws']))} & {fa(round(r['acceptable']))}٪ \\\\")
        L += [r"\bottomrule\end{tabular}\end{table}"]
        swsc = load_json(sw / "scores.json")
        swci = {f"{x} - {y}": list(boot_diff([r["mean"] for r in swsc[x] if "error" not in r],
                                             [r["mean"] for r in swsc[y] if "error" not in r]))
                for x, y in pairs if x in swsc and y in swsc}
        NUM["swap_ci"] = swci
        L.append(r"\noindent اختلاف میانگین (فاصلهٔ اطمینان ۹۵٪):\\" + r"\\".join(
            f"{FA[k.split(' - ')[0]]} − {FA[k.split(' - ')[1]]}: " + r"\lr{%+.2f [%+.2f, %+.2f]}" % tuple(v)
            for k, v in swci.items()) + "\n")
        (gen / "tab_swap.tex").write_text("\n".join(L) + "\n", encoding="utf-8")
    else:
        (gen / "tab_swap.tex").write_text("این آزمایش امشب اجرا نشد.\n", encoding="utf-8")

    # ---------- cost ----------
    L = [r"\begin{table}[H]\centering\small",
         r"\caption{هزینه برای ۳۰ سؤال در هر اجرا: تعداد درخواست به مدل و زمان (ثانیه) روی یک \en{RTX 3090}، به تفکیک اجرا.}",
         r"\begin{tabular}{lccc}\toprule سیستم & تحویل‌شده & درخواست‌ها & ثانیه \\\midrule"]
    for s in SYS:
        t = tab[s]
        L.append(f"{FA[s]} & {' / '.join(fa(x) for x in t['delivered_per_run'])} & {' / '.join(fa(x) for x in t['calls'])} & "
                 f"{' / '.join(fa(x) for x in t['seconds'])} \\\\")
    L += [r"\bottomrule\end{tabular}\end{table}"]
    (gen / "tab_cost.tex").write_text("\n".join(L) + "\n", encoding="utf-8")

    # rounds figure
    fig, axs = plt.subplots(1, 2, figsize=(8, 3))
    for tname, s in (("multi", "multi-agent (ours)"), ("multi_iwf", "multi-agent + IWF critic")):
        br = rounds[tname]["by_round"]
        ks = list(br)
        axs[0].plot(ks, [br[k]["attempts"] for k in ks], marker="o", color=COLOR[s], linewidth=2, label=s)
        axs[1].plot(ks, [br[k]["flaws"] for k in ks], marker="o", color=COLOR[s], linewidth=2, label=s)
    axs[0].set_title("attempts per revision round", fontsize=9)
    axs[1].set_title("rule-based flaws per attempt", fontsize=9)
    for ax in axs:
        ax.set_xlabel("revision round", fontsize=9)
        ax.set_xticks([0, 1, 2])
        style(ax)
    axs[0].legend(fontsize=8, frameon=False)
    save(fig, "rounds", gen, img)

    (F / "numbers.json").write_text(json.dumps(NUM, indent=1, ensure_ascii=False, default=str), encoding="utf-8")
    sys.path.insert(0, str(ROOT / "scripts"))
    import report_text  # noqa: E402  narrative text, README blocks and LaTeX macros built from NUM
    report_text.write(NUM, gen, ROOT, F)
    print("ok:", ", ".join(sorted(p.name for p in gen.iterdir())))


if __name__ == "__main__":
    main()

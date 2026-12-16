"""Blind human evaluation: make a rating form from saved exams, then score the filled forms.

  make : python scripts/human_eval.py make runs/exp30 runs/exp30c --per-system 10 --out human_eval
         -> human_eval/human_eval_form.xlsx (give to raters) + human_eval/human_eval_key.json (keep private)
  score: python scripts/human_eval.py score human_eval/key.json rater1.xlsx rater2.xlsx
             [--scores results/rescore1_rescore_scores.json] [--out results/human1]

Blinding: questions of the three systems are mixed in a random order; the form shows only the
topic, stem, options and the marked answer. Explanations and slide citations are hidden, because the
no-RAG baseline has none and would be recognised. The target Bloom level is hidden too: raters
classify the level themselves, and we compare with the target afterwards.
Rating scheme adapted from Wang et al. (SIGCSE 2025) and the item-writing-flaw literature.
"""
from __future__ import annotations

import argparse
import json
import random
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from exam_orchestra.cli import SYSTEMS  # noqa: E402
from exam_orchestra.schemas import Question  # noqa: E402

KEY_CHOICES = ["Yes", "No - another option is correct", "More than one option is correct",
               "No option is correct", "Cannot tell"]
BLOOM = ["remember", "understand", "apply", "analyze"]
USE = ["Yes - as is", "Yes - with small edits", "No"]  # no commas: Excel lists split on them
SCALE = ["1", "2", "3", "4", "5"]
# (header, allowed values, width)
RATING_COLS = [
    ("Is the marked answer correct?", KEY_CHOICES, 30),
    ("Distractor quality (1-5)", SCALE, 14),
    ("Clarity (1-5)", SCALE, 12),
    ("Bloom level", BLOOM, 14),
    ("Would you use it in an exam?", USE, 22),
    ("Comment (optional)", None, 40),
]
FIXED_COLS = [("Item", 7), ("Topic", 22), ("Question", 60), ("A", 30), ("B", 30), ("C", 30), ("D", 30),
              ("Marked answer", 10)]
INSTRUCTIONS = [
    "Thank you for helping! You will rate multiple-choice questions about a university course.",
    "Some questions were written by different AI systems. You are not told which one; please rate each on its own.",
    "For every row, fill the coloured columns using the drop-down lists:",
    "1. Is the marked answer correct?  Check the marked letter. Choose 'More than one option is correct' if another option is also defensible.",
    "2. Distractor quality (1-5): are the wrong options plausible to a student who did not study, but clearly wrong to one who did?"
    "  1 = obviously wrong or silly, 3 = some plausible, 5 = all plausible and clearly wrong.",
    "3. Clarity (1-5): is the question unambiguous and well written?  1 = confusing, 5 = perfectly clear.",
    "4. Bloom level: what does a student need to do?  remember = recall a fact; understand = explain or compare;"
    " apply = use a rule or formula in a new case; analyze = break down, find the cause, or reason about a design.",
    "5. Would you use it in an exam?  as is / with small edits / no.",
    "Please work alone and do not search the internet. The course slides may be used. About 30-40 minutes in total.",
]


def load_exams(runs: list[str]) -> list[dict]:
    items = []
    for run in runs:
        for stem, name in SYSTEMS.items():
            f = Path(run) / f"{stem}.json"
            if f.exists():
                for x in json.loads(f.read_text(encoding="utf-8")):
                    items.append({"run": Path(run).name, "system": name, "q": Question.model_validate(x)})
    return items


def sample(items: list[dict], per_system: int, seed: int) -> list[dict]:
    """Per system, draw evenly from each run (round-robin), then shuffle all systems together."""
    rng = random.Random(seed)
    by_sys: dict[str, dict[str, list]] = defaultdict(lambda: defaultdict(list))
    for it in items:
        by_sys[it["system"]][it["run"]].append(it)
    chosen = []
    for system, runs in by_sys.items():
        pools = [rng.sample(v, len(v)) for _, v in sorted(runs.items())]
        picked: list[dict] = []
        while len(picked) < per_system and any(pools):
            for p in pools:
                if p and len(picked) < per_system:
                    picked.append(p.pop())
        chosen += picked
    rng.shuffle(chosen)
    return chosen


def cmd_make(a) -> None:
    from openpyxl import Workbook
    from openpyxl.styles import Alignment, Font, PatternFill
    from openpyxl.worksheet.datavalidation import DataValidation

    chosen = sample(load_exams(a.runs), a.per_system, a.seed)
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    wb = Workbook()
    ins = wb.active
    ins.title = "Instructions"
    ins["A1"] = "Rater name:"
    ins["A1"].font = Font(bold=True)
    ins["B1"].fill = PatternFill("solid", fgColor="FFF2CC")
    for i, line in enumerate(INSTRUCTIONS, start=3):
        ins.cell(row=i, column=1, value=line).alignment = Alignment(wrap_text=True, vertical="top")
    ins.column_dimensions["A"].width = 120
    ins.column_dimensions["B"].width = 30

    ws = wb.create_sheet("Rate")
    headers = [h for h, _ in FIXED_COLS] + [h for h, _, _ in RATING_COLS]
    widths = [w for _, w in FIXED_COLS] + [w for _, _, w in RATING_COLS]
    head_fill, rate_fill = PatternFill("solid", fgColor="D9E1F2"), PatternFill("solid", fgColor="FFF2CC")
    for c, (h, w) in enumerate(zip(headers, widths), start=1):
        cell = ws.cell(row=1, column=c, value=h)
        cell.font, cell.fill = Font(bold=True), head_fill
        cell.alignment = Alignment(wrap_text=True, horizontal="center", vertical="center")
        ws.column_dimensions[cell.column_letter].width = w
    ws.freeze_panes = "D2"
    key = []
    for r, it in enumerate(chosen, start=2):
        q = it["q"]
        item = f"Q{r - 1:02d}"
        vals = [item, q.topic, q.stem, *q.options, "ABCD"[q.answer_index]]
        for c, v in enumerate(vals, start=1):
            ws.cell(row=r, column=c, value=v).alignment = Alignment(
                wrap_text=True, vertical="top", horizontal="center" if c in (1, 8) else "left")
        for c in range(len(FIXED_COLS) + 1, len(headers) + 1):
            ws.cell(row=r, column=c).fill = rate_fill
            ws.cell(row=r, column=c).alignment = Alignment(wrap_text=True, vertical="top", horizontal="center")
        key.append({"item": item, "run": it["run"], "system": it["system"], "id": q.id,
                    "target_bloom": q.bloom, "marked": "ABCD"[q.answer_index]})
    last = len(chosen) + 1
    for i, (_, choices, _) in enumerate(RATING_COLS):
        assert not choices or all("," not in c for c in choices)
        if not choices:
            continue
        col = ws.cell(row=1, column=len(FIXED_COLS) + 1 + i).column_letter
        dv = DataValidation(type="list", formula1='"' + ",".join(choices) + '"', allow_blank=True)
        dv.add(f"{col}2:{col}{last}")
        ws.add_data_validation(dv)
    wb.save(out / "human_eval_form.xlsx")
    (out / "human_eval_key.json").write_text(json.dumps(key, indent=1), encoding="utf-8")
    counts = defaultdict(int)
    for k in key:
        counts[k["system"]] += 1
    print(f"wrote {out/'human_eval_form.xlsx'} ({len(key)} questions: {dict(counts)}) and the private key")


# ---------- scoring ----------

def read_form(path: str) -> tuple[str, dict[str, dict]]:
    from openpyxl import load_workbook
    wb = load_workbook(path, data_only=True)
    rater = str(wb["Instructions"]["B1"].value or Path(path).stem)
    ws = wb["Rate"]
    headers = [c.value for c in ws[1]]
    rows = {}
    for row in ws.iter_rows(min_row=2, values_only=True):
        if row[0]:
            rows[str(row[0])] = dict(zip(headers, row))
    return rater, rows


def _num(v) -> float | None:
    try:
        return float(v)
    except (TypeError, ValueError):
        return None


def spearman(x: list[float], y: list[float]) -> float | None:
    def ranks(v):
        order = sorted(range(len(v)), key=lambda i: v[i])
        r = [0.0] * len(v)
        i = 0
        while i < len(v):
            j = i
            while j + 1 < len(v) and v[order[j + 1]] == v[order[i]]:
                j += 1
            for k in range(i, j + 1):
                r[order[k]] = (i + j) / 2
            i = j + 1
        return r
    if len(x) < 3:
        return None
    rx, ry = ranks(x), ranks(y)
    mx, my = sum(rx) / len(rx), sum(ry) / len(ry)
    cov = sum((a - mx) * (b - my) for a, b in zip(rx, ry))
    vx, vy = sum((a - mx) ** 2 for a in rx), sum((b - my) ** 2 for b in ry)
    return cov / (vx * vy) ** 0.5 if vx and vy else None


def weighted_kappa(x: list[float], y: list[float], cats: list[float]) -> float | None:
    """Quadratic-weighted Cohen's kappa for two raters on an ordinal scale."""
    if not x:
        return None
    k, n = len(cats), len(x)
    idx = {c: i for i, c in enumerate(cats)}
    obs = [[0.0] * k for _ in range(k)]
    for a, b in zip(x, y):
        obs[idx[a]][idx[b]] += 1 / n
    px = [sum(r) for r in obs]
    py = [sum(obs[i][j] for i in range(k)) for j in range(k)]
    w = [[(i - j) ** 2 / (k - 1) ** 2 for j in range(k)] for i in range(k)]
    do = sum(w[i][j] * obs[i][j] for i in range(k) for j in range(k))
    de = sum(w[i][j] * px[i] * py[j] for i in range(k) for j in range(k))
    return 1 - do / de if de else None


def cmd_score(a) -> None:
    key = {k["item"]: k for k in json.loads(Path(a.key).read_text(encoding="utf-8"))}
    forms = [read_form(p) for p in a.forms]
    H_KEY, H_DIS, H_CLA, H_BLO, H_USE = (h for h, _, _ in RATING_COLS[:5])
    per_sys: dict[str, dict[str, list]] = defaultdict(lambda: defaultdict(list))
    for _, rows in forms:
        for item, r in rows.items():
            k = key.get(item)
            if not k or r.get(H_KEY) is None:
                continue
            s = per_sys[k["system"]]
            s["key_ok"].append(r[H_KEY] == "Yes")
            s["multi_correct"].append(r[H_KEY] == "More than one option is correct")
            if _num(r.get(H_DIS)) is not None:
                s["distractors"].append(_num(r[H_DIS]))
            if _num(r.get(H_CLA)) is not None:
                s["clarity"].append(_num(r[H_CLA]))
            if r.get(H_BLO):
                s["bloom_match"].append(r[H_BLO] == k["target_bloom"])
            if r.get(H_USE):
                s["usable"].append(r[H_USE] != "No")
    pct = lambda v: f"{100 * sum(v) / len(v):.0f}%" if v else "-"  # noqa: E731
    avg = lambda v: f"{sum(v) / len(v):.2f}" if v else "-"  # noqa: E731
    lines = [f"Raters: {', '.join(r for r, _ in forms)}", "",
             "| system | ratings | marked answer correct | >1 correct | distractors | clarity | Bloom = target | usable |",
             "|---|---|---|---|---|---|---|---|"]
    for system in SYSTEMS.values():
        s = per_sys.get(system)
        if s:
            lines.append(f"| {system} | {len(s['key_ok'])} | {pct(s['key_ok'])} | {pct(s['multi_correct'])} | "
                         f"{avg(s['distractors'])} | {avg(s['clarity'])} | {pct(s['bloom_match'])} | {pct(s['usable'])} |")

    if len(forms) >= 2:  # agreement between the first two raters
        (r1, f1), (r2, f2) = forms[:2]
        both = [i for i in f1 if i in f2]
        lines += ["", f"Agreement {r1} vs {r2} ({len(both)} items):"]
        for h, cats in ((H_DIS, [1, 2, 3, 4, 5]), (H_CLA, [1, 2, 3, 4, 5])):
            pairs = [(_num(f1[i][h]), _num(f2[i][h])) for i in both]
            pairs = [p for p in pairs if None not in p]
            kap = weighted_kappa([p[0] for p in pairs], [p[1] for p in pairs], cats)
            lines.append(f"- {h}: weighted kappa = {kap:.2f}" if kap is not None else f"- {h}: -")
        for h in (H_KEY, H_BLO, H_USE):
            pairs = [(f1[i][h], f2[i][h]) for i in both if f1[i][h] and f2[i][h]]
            if pairs:
                lines.append(f"- {h}: exact agreement = {100 * sum(x == y for x, y in pairs) / len(pairs):.0f}%")

    if a.scores:  # human (mean over raters) vs the frozen LLM evaluator, per question
        ev = {}
        for run_sys, rows in json.loads(Path(a.scores).read_text(encoding="utf-8")).items():
            run, system = run_sys.split("/", 1)
            for r in rows:
                if "error" not in r:
                    ev[(run, system, r["id"])] = r
        pairs = defaultdict(list)
        key_agree = []
        for item, k in key.items():
            e = ev.get((k["run"], k["system"], k["id"]))
            ratings = [rows[item] for _, rows in forms if item in rows]
            if not e or not ratings:
                continue
            for h, m in ((H_DIS, "distractor_quality"), (H_CLA, "clarity")):
                hv = [_num(r[h]) for r in ratings if _num(r.get(h)) is not None]
                if hv:
                    pairs[m].append((sum(hv) / len(hv), e[m]))
            hk = [r[H_KEY] == "Yes" for r in ratings if r.get(H_KEY)]
            if hk:
                key_agree.append((sum(hk) / len(hk) >= 0.5) == (e["correct_answer"] >= 4))
        lines += ["", "Human (mean of raters) vs LLM evaluator:"]
        for m, p in pairs.items():
            rho = spearman([x for x, _ in p], [y for _, y in p])
            lines.append(f"- {m}: Spearman rho = {rho:.2f} (n={len(p)})" if rho is not None else f"- {m}: -")
        if key_agree:
            lines.append(f"- marked answer correct (human majority vs evaluator score >= 4): "
                         f"agreement = {100 * sum(key_agree) / len(key_agree):.0f}% (n={len(key_agree)})")
    text = "\n".join(lines) + "\n"
    print(text)
    if a.out:
        Path(a.out).mkdir(parents=True, exist_ok=True)
        (Path(a.out) / "human_eval_results.md").write_text(text, encoding="utf-8")


def main(argv: list[str] | None = None) -> None:
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    m = sub.add_parser("make")
    m.add_argument("runs", nargs="+")
    m.add_argument("--per-system", type=int, default=10)
    m.add_argument("--seed", type=int, default=0)
    m.add_argument("--out", default="human_eval")
    s = sub.add_parser("score")
    s.add_argument("key")
    s.add_argument("forms", nargs="+")
    s.add_argument("--scores", default=None)
    s.add_argument("--out", default=None)
    a = ap.parse_args(argv)
    cmd_make(a) if a.cmd == "make" else cmd_score(a)


if __name__ == "__main__":
    main()

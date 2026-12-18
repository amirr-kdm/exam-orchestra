"""Render the TikZ diagrams of the Persian report as English PNGs for the README.

Usage: python scripts/make_diagrams.py   (needs pdflatex and pymupdf)
Takes every tikzpicture from docs/report_fa/report.tex (they are drawn in English inside \\begin{latin}),
compiles them on separate pages and crops each page to its drawing -> docs/img/<name>.png.
"""
from __future__ import annotations

import re
import subprocess
from pathlib import Path

import pymupdf

ROOT = Path(__file__).resolve().parents[1]
NAMES = ["architecture_flow", "question_loop", "ingest", "infrastructure", "experiment_design"]


def main() -> None:
    s = (ROOT / "docs/report_fa/report.tex").read_text(encoding="utf-8")
    colors = s[s.index(r"\definecolor{cplan}"):s.index("% جعبهٔ نکته")]
    pics = re.findall(r"\\begin\{tikzpicture\}.*?\\end\{tikzpicture\}", s, re.S)
    doc = ("\\documentclass{article}\n\\usepackage[paperwidth=40cm,paperheight=40cm,margin=1cm]{geometry}\n"
           "\\usepackage{tikz,graphicx}\n\\usepackage[table]{xcolor}\n"
           "\\usetikzlibrary{arrows.meta,positioning,shapes.geometric,fit,backgrounds,calc}\n"
           "\\renewcommand{\\familydefault}{\\sfdefault}\n" + colors + "\\pagestyle{empty}\n\\begin{document}\n"
           + "\n\\newpage\n".join(pics) + "\n\\end{document}\n")
    work = ROOT / "docs/figures"
    work.mkdir(parents=True, exist_ok=True)
    (work / "figures.tex").write_text(doc, encoding="utf-8")
    subprocess.run(["pdflatex", "-interaction=nonstopmode", "figures.tex"], cwd=work, check=True,
                   stdout=subprocess.DEVNULL)
    out = ROOT / "docs/img"
    out.mkdir(parents=True, exist_ok=True)
    for page, name in zip(pymupdf.open(work / "figures.pdf"), NAMES):
        r = None
        for d in page.get_drawings():
            r = d["rect"] if r is None else r | d["rect"]
        for b in page.get_text("blocks"):
            r = r | pymupdf.Rect(b[:4])
        page.get_pixmap(dpi=220, clip=r + (-12, -12, 12, 12)).save(out / f"{name}.png")
        print(out / f"{name}.png")
    for ext in ("aux", "log"):
        (work / f"figures.{ext}").unlink(missing_ok=True)


if __name__ == "__main__":
    main()

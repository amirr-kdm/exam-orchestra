"""Write an exam to disk: JSON (machine), Markdown (for human review), Moodle XML (import into a course)."""
from __future__ import annotations

import json
import re
from pathlib import Path
from xml.sax.saxutils import escape

from .schemas import Chunk, Question


def to_moodle_xml(questions: list[Question]) -> str:
    parts = ['<?xml version="1.0" encoding="UTF-8"?>', "<quiz>"]
    for q in questions:
        parts.append(f'<question type="multichoice"><name><text>{escape(q.topic)} {q.id}</text></name>')
        parts.append(f'<questiontext format="html"><text>{escape(q.stem)}</text></questiontext>')
        parts.append(f'<generalfeedback format="html"><text>{escape(q.explanation)}</text></generalfeedback>')
        parts.append("<single>true</single><shuffleanswers>true</shuffleanswers>")
        for i, opt in enumerate(q.options):
            frac = 100 if i == q.answer_index else 0
            parts.append(f'<answer fraction="{frac}" format="html"><text>{escape(opt)}</text></answer>')
        parts.append("</question>")
    parts.append("</quiz>")
    return "\n".join(parts)


def cite(chunk_id: str, chunks_by_id: dict[str, Chunk] | None) -> str:
    """'Lecture-Slides (1)#98' -> 'Lecture-Slides (1), p.270-275' (the slide pages a reader can open)."""
    c = (chunks_by_id or {}).get(chunk_id)
    if c is None:
        return chunk_id
    pages = [int(x) for x in re.findall(r"\[p\.(\d+)\]", c.text)] or [c.page]
    lo, hi = min(pages), max(pages)
    return f"{c.source}, p.{lo}" + (f"-{hi}" if hi != lo else "")


def to_markdown(questions: list[Question], title: str = "Exam",
                chunks_by_id: dict[str, Chunk] | None = None) -> str:
    lines = [f"# {title}", ""]
    for n, q in enumerate(questions, 1):
        lines.append(f"**{n}. [{q.topic} / {q.bloom}]** {q.stem}")
        for i, opt in enumerate(q.options):
            mark = " (correct)" if i == q.answer_index else ""
            lines.append(f"   {'ABCD'[i]}. {opt}{mark}")
        lines.append(f"   _Why:_ {q.explanation}  _Evidence:_ {'; '.join(cite(i, chunks_by_id) for i in q.evidence_chunk_ids) or 'none'}")
        lines.append("")
    return "\n".join(lines)


def write_exam(questions: list[Question], out_dir: str | Path, name: str,
               chunks_by_id: dict[str, Chunk] | None = None) -> None:
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    (out / f"{name}.json").write_text(json.dumps([q.model_dump() for q in questions], ensure_ascii=False, indent=1), encoding="utf-8")
    (out / f"{name}.md").write_text(to_markdown(questions, name, chunks_by_id), encoding="utf-8")
    (out / f"{name}.moodle.xml").write_text(to_moodle_xml(questions), encoding="utf-8")

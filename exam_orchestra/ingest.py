"""Step 1 of the pipeline: turn slide PDFs into retrievable chunks.

Real slides are noisy, so text goes through three cleaning passes before chunking:
1. Extraction with pdfium (keeps word spacing better than pure-Python parsers).
2. Boilerplate removal: lines repeated on many slides (lecturer name, course name,
   navigation breadcrumbs, page numbers) are dropped; they would pollute retrieval.
3. Formula debris removal: math typeset in PDFs often comes out as 1-2 character
   lines ("R", "B", "A", "ˆ"). Such lines are dropped; slides that lose most of their
   text this way are treated as picture slides and can be described by a vision model.
Each chunk remembers its file and first page so every question can cite its source.
"""
from __future__ import annotations

import json
import re
from collections import Counter
from pathlib import Path

from .schemas import Chunk

MIN_TEXT = 80          # a slide with less clean text than this is a "picture slide"
BOILERPLATE_RATIO = 0.3  # a line on >= 30% of a deck's slides is boilerplate
WORD = re.compile(r"[^\W\d_]{3,}")  # 3+ letters in a row, any alphabet
REPEAT_MIN = 6         # a short line seen on this many slides is a running header, even in a merged deck
CREDIT = re.compile(r"(image courtesy|courtesy of|©|\(c\)\s*\d{4}|all rights reserved)", re.I)
ARABIC = re.compile(r"[\u0600-\u06FF]")  # Persian/Arabic script (English-only corpus for now)


def clean(text: str) -> str:
    text = text.replace(" ", " ").replace("\r", "\n")
    text = re.sub(r"[ \t]+", " ", text)
    text = re.sub(r"\n{2,}", "\n", text)
    return text.strip()


def extract_pages(path: Path) -> list[str]:
    """Raw text per page: pdfium if installed, pypdf as a fallback; .txt/.md split on blank lines."""
    if path.suffix.lower() != ".pdf":
        raw = path.read_text(encoding="utf-8")
        return [b for b in re.split(r"\n\s*\n", raw) if b.strip()]
    try:
        import pypdfium2 as pdfium
        pdf = pdfium.PdfDocument(str(path))
        return [pdf[i].get_textpage().get_text_range() for i in range(len(pdf))]
    except ImportError:
        from pypdf import PdfReader
        return [p.extract_text() or "" for p in PdfReader(str(path)).pages]


def is_noise(ln: str, count: int, limit: float, drop_arabic: bool) -> bool:
    return (count >= limit                                  # boilerplate across the deck
            or (count >= REPEAT_MIN and len(ln) < 60)       # running header of one lecture in a merged deck
            or ln.isdigit()                                 # page numbers
            or not WORD.search(ln)                          # formula debris: no real word in the line
            or bool(CREDIT.search(ln))                      # image credits, copyright lines
            or (drop_arabic and bool(ARABIC.search(ln))))   # garbled Persian from the PDF text layer


def strip_noise(pages: list[str], drop_arabic: bool = True) -> list[str]:
    split = [[ln.strip() for ln in clean(p).split("\n") if ln.strip()] for p in pages]
    counts = Counter(ln for lines in split for ln in set(lines))
    limit = max(3, BOILERPLATE_RATIO * len(pages))
    return ["\n".join(ln for ln in lines if not is_noise(ln, counts[ln], limit, drop_arabic)) for lines in split]


def read_pages(path: Path, describe_image=None) -> list[tuple[int, str]]:
    """Clean text of every slide. If `describe_image` is given (vision.py), picture
    slides are described by the vision model instead of being skipped."""
    pages = []
    print(f"{path.name}", flush=True)
    for i, text in enumerate(strip_noise(extract_pages(path)), start=1):
        if len(text) < MIN_TEXT and describe_image is not None and path.suffix.lower() == ".pdf":
            print(f"  {path.name} p.{i}: describing picture slide", flush=True)
            desc = describe_image(path, i)
            if desc:
                text = f"{text}\n[figure] {clean(desc)}".strip()
        if len(text) > 30:
            pages.append((i, text))
    return pages


def chunk_pages(source: str, pages: list[tuple[int, str]], chunk_chars: int = 1200) -> list[Chunk]:
    """Greedy merge of consecutive slides until the chunk is big enough."""
    chunks: list[Chunk] = []
    buf, start_page = "", None
    for page_no, text in pages:
        if start_page is None:
            start_page = page_no
        buf = f"{buf}\n[p.{page_no}] {text}" if buf else f"[p.{page_no}] {text}"
        if len(buf) >= chunk_chars:
            chunks.append(Chunk(id=f"{source}#{len(chunks)}", source=source, page=start_page, text=buf))
            buf, start_page = "", None
    if buf:
        chunks.append(Chunk(id=f"{source}#{len(chunks)}", source=source, page=start_page or 1, text=buf))
    return chunks


def load_corpus(paths: list[str | Path], chunk_chars: int = 1200, describe_image=None) -> list[Chunk]:
    chunks: list[Chunk] = []
    for p in map(Path, paths):
        chunks.extend(chunk_pages(p.stem, read_pages(p, describe_image), chunk_chars))
    return chunks


def save_chunks(chunks: list[Chunk], path: str | Path) -> None:
    """Cache: run the (slow, GPU) ingestion once, then every experiment reads this file."""
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    Path(path).write_text(json.dumps([c.model_dump() for c in chunks], ensure_ascii=False, indent=1), encoding="utf-8")


def load_chunks(path: str | Path) -> list[Chunk]:
    return [Chunk.model_validate(d) for d in json.loads(Path(path).read_text(encoding="utf-8"))]

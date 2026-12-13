"""Step 1 of the pipeline: turn slide PDFs into retrievable chunks.

Slides are short and scattered, so we keep each page's text, then merge small
neighbouring pages into chunks of about `chunk_chars` characters. Every chunk
remembers its file and first page, which is how a question later cites its source.
"""
from __future__ import annotations

import json
import re
from pathlib import Path

from pypdf import PdfReader

from .schemas import Chunk


def clean(text: str) -> str:
    text = text.replace(" ", " ")
    text = re.sub(r"[ \t]+", " ", text)
    text = re.sub(r"\n{2,}", "\n", text)
    return text.strip()


MIN_TEXT = 80  # a slide with less text than this is treated as a picture slide


def read_pdf_pages(path: Path, describe_image=None) -> list[tuple[int, str]]:
    """Text of every slide. If `describe_image` is given (a vision model, see vision.py),
    slides with almost no text are rendered and described instead of skipped."""
    reader = PdfReader(str(path))
    pages = []
    for i, page in enumerate(reader.pages, start=1):
        text = clean(page.extract_text() or "")
        if len(text) < MIN_TEXT and describe_image is not None:
            desc = describe_image(path, i)
            if desc:
                text = f"{text}\n[figure] {clean(desc)}".strip()
        if len(text) > 30:  # skip title-only slides
            pages.append((i, text))
    return pages


def chunk_pages(source: str, pages: list[tuple[int, str]], chunk_chars: int = 1200) -> list[Chunk]:
    """Greedy merge of consecutive pages until the chunk is big enough."""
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
    """Load PDFs (or .txt/.md files, handy for tests) into one list of chunks."""
    chunks: list[Chunk] = []
    for p in map(Path, paths):
        if p.suffix.lower() == ".pdf":
            pages = read_pdf_pages(p, describe_image)
        else:  # plain text: blank-line separated blocks act as "pages"
            blocks = [clean(b) for b in p.read_text(encoding="utf-8").split("\n\n")]
            pages = [(i, b) for i, b in enumerate(blocks, start=1) if b]
        chunks.extend(chunk_pages(p.stem, pages, chunk_chars))
    return chunks


def save_chunks(chunks: list[Chunk], path: str | Path) -> None:
    """Cache: run the (slow, GPU) ingestion once, then every experiment reads this file."""
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    Path(path).write_text(json.dumps([c.model_dump() for c in chunks], ensure_ascii=False, indent=1), encoding="utf-8")


def load_chunks(path: str | Path) -> list[Chunk]:
    return [Chunk.model_validate(d) for d in json.loads(Path(path).read_text(encoding="utf-8"))]

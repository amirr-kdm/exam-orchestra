"""Describe picture-only slides (diagrams, ER models, trees, automata) with a vision LLM.

Gemma 4 on the GPU server accepts images through the same OpenAI-compatible API.
The page is rendered to PNG and sent as a base64 data URL.

Robustness (learned the hard way on a 919-page run):
- every description is saved to a cache file the moment it is made, so a crash or a
  dropped tunnel never loses finished pages, and a rerun resumes where it stopped;
- each call has a short timeout, no automatic retries and a cap on output length,
  so one slide the model gets stuck on is skipped instead of killing the whole run.
"""
from __future__ import annotations

import base64
import io
import json
import time
from pathlib import Path

import openai

PROMPT = ("This is one slide from a university course. Describe its educational content so a "
          "teacher could write exam questions from your text alone: name every entity, label, "
          "arrow, value and relationship in diagrams, and transcribe any text and formulas. "
          "Be factual and concise (at most 150 words), no intro.")


class FigureCache:
    """A JSON file {"<file>#<page>": "description"} written after every page."""

    def __init__(self, path: str | Path):
        self.path = Path(path)
        self.data: dict[str, str] = json.loads(self.path.read_text(encoding="utf-8")) if self.path.exists() else {}

    def get(self, key: str) -> str | None:
        v = self.data.get(key)
        return v if v else None  # empty entries are retried

    def put(self, key: str, value: str) -> None:
        self.data[key] = value
        self.path.parent.mkdir(parents=True, exist_ok=True)
        tmp = self.path.with_suffix(".tmp")
        tmp.write_text(json.dumps(self.data, ensure_ascii=False, indent=1), encoding="utf-8")
        tmp.replace(self.path)  # atomic: a crash mid-write never corrupts the cache


def make_describer(client, model: str, cache_path: str | Path, scale: float = 1.5,
                   timeout_s: int = 120, max_tokens: int = 400):
    import pypdfium2 as pdfium

    cache = FigureCache(cache_path)
    fast = client.with_options(timeout=timeout_s, max_retries=0)
    stats = {"done": 0, "cached": 0, "skipped": 0}

    def describe(pdf_path: Path, page_no: int) -> str:
        key = f"{pdf_path.name}#{page_no}"
        hit = cache.get(key)
        if hit is not None:
            stats["cached"] += 1
            return hit
        t0 = time.perf_counter()
        try:
            pdf = pdfium.PdfDocument(str(pdf_path))
            img = pdf[page_no - 1].render(scale=scale).to_pil()
            buf = io.BytesIO()
            img.save(buf, format="PNG")
            url = "data:image/png;base64," + base64.b64encode(buf.getvalue()).decode()
            # reasoning_effort="none": Gemma 4 "thinks" before answering and the thinking
            # counts toward max_tokens; describing a slide needs no reasoning, and with
            # thinking on, the cap was spent before any description was written.
            resp = fast.chat.completions.create(
                model=model, temperature=0.0, max_tokens=max_tokens, reasoning_effort="none",
                messages=[{"role": "user", "content": [
                    {"type": "text", "text": PROMPT},
                    {"type": "image_url", "image_url": {"url": url}}]}])
            text = resp.choices[0].message.content or ""
        except openai.APIConnectionError as e:
            if isinstance(e, openai.APITimeoutError):
                pass  # the model got stuck on THIS slide: skip it (below)
            else:
                # tunnel or server is down: stop the run. Finished pages are already in the
                # cache, so rerunning the same command resumes from here.
                raise SystemExit(f"Lost connection to the LLM server at {key}: {e}. "
                                 "Reopen the tunnel and rerun the same command to resume.")
            stats["skipped"] += 1
            print(f"    skipped (timeout) after {time.perf_counter() - t0:.0f}s", flush=True)
            cache.put(key, "")
            return ""
        except Exception as e:  # a broken page or an odd server reply: skip this slide only
            stats["skipped"] += 1
            print(f"    skipped ({type(e).__name__}) after {time.perf_counter() - t0:.0f}s", flush=True)
            cache.put(key, "")  # recorded for the stats; empty entries are retried on a rerun
            return ""
        if not text.strip():  # empty answer: do not cache, so a rerun tries this slide again
            stats["skipped"] += 1
            print(f"    EMPTY answer after {time.perf_counter() - t0:.0f}s (not cached)", flush=True)
            return ""
        stats["done"] += 1
        print(f"    ok in {time.perf_counter() - t0:.0f}s, {len(text)} chars", flush=True)
        cache.put(key, text)
        return text

    describe.stats = stats
    return describe

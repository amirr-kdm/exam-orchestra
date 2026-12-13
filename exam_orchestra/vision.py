"""Describe picture-only slides (diagrams, ER models, trees, automata) with a vision LLM.

Gemma 4 on the GPU server accepts images through the same OpenAI-compatible API.
The page is rendered to PNG and sent as a base64 data URL. Runs on the server only;
the result is cached in chunks.json so laptops never need the vision model.
"""
from __future__ import annotations

import base64
import io
from pathlib import Path

PROMPT = ("This is one slide from a university course. Describe its educational content so a "
          "teacher could write exam questions from your text alone: name every entity, label, "
          "arrow, value and relationship in diagrams, and transcribe any text. Be factual, no intro.")


def make_describer(client, model: str, scale: float = 1.5):
    import pypdfium2 as pdfium  # optional dependency: pip install '.[vision]'

    def describe(pdf_path: Path, page_no: int) -> str:
        pdf = pdfium.PdfDocument(str(pdf_path))
        img = pdf[page_no - 1].render(scale=scale).to_pil()
        buf = io.BytesIO()
        img.save(buf, format="PNG")
        url = "data:image/png;base64," + base64.b64encode(buf.getvalue()).decode()
        resp = client.chat.completions.create(model=model, temperature=0.0, messages=[{
            "role": "user", "content": [{"type": "text", "text": PROMPT},
                                        {"type": "image_url", "image_url": {"url": url}}]}])
        return resp.choices[0].message.content or ""

    return describe

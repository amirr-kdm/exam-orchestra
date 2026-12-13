"""The R in RAG: find the slide chunks relevant to a topic or a question.

Two interchangeable backends behind one interface:
- BM25: classic keyword ranking, no model needed, fast, a strong baseline.
- Dense: embeddings from the LLM server (e.g. nomic-embed-text on Ollama),
  ranked by cosine similarity; better at paraphrases.
Agents only call `search(query, k)`, so the backend is a config choice.
"""
from __future__ import annotations

import math
import re
from collections import Counter
from typing import Protocol

import numpy as np

from .schemas import Chunk

TOKEN = re.compile(r"[A-Za-z0-9_]+")
STOP = set("the a an of to in and or is are be for on with as by that this it from at which".split())


def stem(w: str) -> str:
    """Tiny suffix stripper so 'intrinsics' matches 'intrinsic' and 'cameras' matches 'camera'."""
    for suf in ("ations", "ation", "ings", "ing", "ies", "es", "s", "ed"):
        if len(w) > len(suf) + 3 and w.endswith(suf):
            return w[: -len(suf)] + ("y" if suf == "ies" else "")
    return w


def tokenize(text: str) -> list[str]:
    return [stem(t) for t in (w.lower() for w in TOKEN.findall(text)) if t not in STOP]


class Retriever(Protocol):
    def search(self, query: str, k: int = 4) -> list[Chunk]: ...


class BM25Retriever:
    def __init__(self, chunks: list[Chunk], k1: float = 1.5, b: float = 0.75):
        self.chunks = chunks
        self.docs = [tokenize(c.text) for c in chunks]
        self.k1, self.b = k1, b
        self.avgdl = sum(map(len, self.docs)) / max(len(self.docs), 1)
        df = Counter(t for d in self.docs for t in set(d))
        n = len(self.docs)
        self.idf = {t: math.log(1 + (n - f + 0.5) / (f + 0.5)) for t, f in df.items()}
        self.tf = [Counter(d) for d in self.docs]

    def score(self, query: str) -> list[float]:
        q = tokenize(query)
        scores = []
        for tf, d in zip(self.tf, self.docs):
            s = 0.0
            for t in q:
                if t in tf:
                    f = tf[t]
                    s += self.idf[t] * f * (self.k1 + 1) / (f + self.k1 * (1 - self.b + self.b * len(d) / self.avgdl))
            scores.append(s)
        return scores

    def search(self, query: str, k: int = 4) -> list[Chunk]:
        scores = self.score(query)
        order = sorted(range(len(scores)), key=lambda i: scores[i], reverse=True)
        return [self.chunks[i] for i in order[:k] if scores[i] > 0] or self.chunks[:k]


class DenseRetriever:
    def __init__(self, chunks: list[Chunk], client, model: str):
        self.chunks, self.client, self.model = chunks, client, model
        self.matrix = self._embed([c.text for c in chunks])

    def _embed(self, texts: list[str]) -> np.ndarray:
        rows = []
        for i in range(0, len(texts), 32):  # batches keep each request small
            resp = self.client.embeddings.create(model=self.model, input=texts[i:i + 32])
            rows += [d.embedding for d in resp.data]
        m = np.array(rows, dtype=np.float32)
        return m / (np.linalg.norm(m, axis=1, keepdims=True) + 1e-9)

    def search(self, query: str, k: int = 4) -> list[Chunk]:
        q = self._embed([query])[0]
        sims = self.matrix @ q
        return [self.chunks[i] for i in np.argsort(-sims)[:k]]


class HybridRetriever:
    """BM25 (exact terms, formulas, names) + dense (meaning, paraphrases), merged with
    reciprocal rank fusion: score = sum over rankers of 1 / (60 + rank)."""

    def __init__(self, chunks: list[Chunk], client, model: str):
        self.bm25, self.dense = BM25Retriever(chunks), DenseRetriever(chunks, client, model)

    def search(self, query: str, k: int = 4) -> list[Chunk]:
        fused: dict[str, float] = {}
        by_id: dict[str, Chunk] = {}
        for ranker in (self.bm25, self.dense):
            for rank, c in enumerate(ranker.search(query, 20)):
                fused[c.id] = fused.get(c.id, 0.0) + 1.0 / (60 + rank)
                by_id[c.id] = c
        return [by_id[i] for i in sorted(fused, key=fused.get, reverse=True)[:k]]


def build_retriever(chunks: list[Chunk], backend: str = "bm25", client=None, model: str = "") -> Retriever:
    if backend == "bm25":
        return BM25Retriever(chunks)
    if backend in ("ollama", "dense"):
        return DenseRetriever(chunks, client, model)
    if backend == "hybrid":
        return HybridRetriever(chunks, client, model)
    raise ValueError(f"unknown retriever backend: {backend}")


def format_context(chunks: list[Chunk]) -> str:
    """How retrieved chunks are shown to an agent: each one tagged with its id."""
    return "\n\n".join(f"<chunk id=\"{c.id}\" source=\"{c.source}\" page=\"{c.page}\">\n{c.text}\n</chunk>"
                       for c in chunks)

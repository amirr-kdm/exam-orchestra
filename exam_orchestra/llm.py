"""Thin wrapper around any OpenAI-compatible chat API (Ollama, vLLM, OpenAI).

The key helper is `chat_json`: it asks the model for JSON, validates it against
a Pydantic schema and retries with the error message if the model got it wrong.
Small local models break JSON often, so this retry loop matters.
"""
from __future__ import annotations

import json
import re
import time
from dataclasses import dataclass, field
from typing import TypeVar

from openai import OpenAI
from pydantic import BaseModel, ValidationError

from .config import LLMConfig

T = TypeVar("T", bound=BaseModel)


@dataclass
class Usage:
    """Running cost counters, reported in the experiment results."""
    calls: int = 0
    prompt_tokens: int = 0
    completion_tokens: int = 0
    seconds: float = 0.0
    truncated: int = 0               # replies cut off by max_tokens
    by_role: dict[str, int] = field(default_factory=dict)


class LLM:
    def __init__(self, cfg: LLMConfig):
        self.cfg = cfg
        self.client = OpenAI(base_url=cfg.base_url, api_key=cfg.api_key, timeout=cfg.timeout_s,
                             max_retries=cfg.max_retries)
        self.usage = Usage()

    def chat(self, role: str, system: str, user: str, max_tokens: int | None = None) -> str:
        start = time.perf_counter()
        extra = {}
        if self.cfg.reasoning_effort is not None:
            extra["reasoning_effort"] = self.cfg.reasoning_effort
        resp = self.client.chat.completions.create(
            model=self.cfg.model_for(role),
            temperature=self.cfg.temperature_for(role),
            max_tokens=max_tokens or self.cfg.max_tokens,
            messages=[{"role": "system", "content": system},
                      {"role": "user", "content": user}],
            **extra,
        )
        self.usage.calls += 1
        self.usage.seconds += time.perf_counter() - start
        self.usage.by_role[role] = self.usage.by_role.get(role, 0) + 1
        if resp.usage:
            self.usage.prompt_tokens += resp.usage.prompt_tokens or 0
            self.usage.completion_tokens += resp.usage.completion_tokens or 0
        if resp.choices[0].finish_reason == "length":
            self.usage.truncated += 1
        return resp.choices[0].message.content or ""

    def chat_json(self, role: str, system: str, user: str, schema: type[T], retries: int = 2,
                  max_tokens: int | None = None) -> T:
        system = (system + "\n\nReply with ONE JSON object only, no prose, matching this JSON schema:\n"
                  + json.dumps(schema.model_json_schema()))
        last_err = ""
        for _ in range(retries + 1):
            prompt = user if not last_err else (
                f"{user}\n\nYour previous reply was invalid: {last_err}\nReturn corrected JSON only.")
            raw = self.chat(role, system, prompt, max_tokens)
            try:
                return schema.model_validate(extract_json(raw))
            except (ValueError, ValidationError) as e:
                last_err = str(e)[:500]
        raise RuntimeError(f"{role}: model did not return valid {schema.__name__}: {last_err}")


def extract_json(text: str) -> dict:
    """Pull the first JSON object out of a reply (models often wrap it in ``` fences)."""
    text = re.sub(r"<think>.*?</think>", "", text, flags=re.S)  # drop reasoning traces
    fenced = re.search(r"```(?:json)?\s*(\{.*?\})\s*```", text, flags=re.S)
    if fenced:
        text = fenced.group(1)
    start, end = text.find("{"), text.rfind("}")
    if start == -1 or end == -1:
        raise ValueError("no JSON object found")
    return json.loads(fix_latex_escapes(text[start:end + 1]))


# LaTeX commands whose backslash JSON would misread (\text -> TAB + "ext", \frac -> form feed + "rac", ...)
# or reject (\alpha). Only these are doubled, so a real "\n" newline in the JSON stays a newline.
_LATEX = ("text|textbf|mathrm|mathbf|frac|times|theta|tau|beta|nu|rho|alpha|gamma|delta|lambda|mu|sigma|phi|psi|"
          "omega|pi|cdot|sqrt|sum|int|begin|end|left|right|nabla|neq|leq|geq|approx|infty|partial|vec|hat|bar|"
          "dot|ddot|top|matrix|bmatrix|pmatrix|quad|in|sin|cos|tan|arctan|atan|exp|log|det|operatorname")
_LATEX_RE = re.compile(r"(?<!\\)\\(" + _LATEX + r")(?![A-Za-z])")


def fix_latex_escapes(s: str) -> str:
    return _LATEX_RE.sub(r"\\\\\1", s)

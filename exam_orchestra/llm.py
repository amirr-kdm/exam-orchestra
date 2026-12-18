"""Thin wrapper around any OpenAI-compatible chat API (Ollama, vLLM, OpenAI).

The key helper is `chat_json`: it asks the model for JSON, validates it against
a Pydantic schema and retries with the error message if the model got it wrong.
Small local models break JSON often, so this retry loop matters.
"""
from __future__ import annotations

import json
import re
import sys
import time
from dataclasses import dataclass, field
from typing import TypeVar

import httpx2 as httpx  # the HTTP library the openai client is built on
from openai import DefaultHttpxClient, OpenAI
from pydantic import BaseModel, ValidationError

from .config import LLMConfig

T = TypeVar("T", bound=BaseModel)

# Errors that mean "the server is unreachable" (tunnel or internet down), not "the request was bad".
_DOWN = (httpx.ConnectError, httpx.ReadError, httpx.WriteError, httpx.RemoteProtocolError)


class WaitForServer(httpx.HTTPTransport):
    """Transport that, when the server is unreachable, waits and resends the SAME request instead of
    failing. A long run whose tunnel or internet drops therefore pauses at the exact call it was on and
    continues from there once the connection is back: no finished work is lost and nothing is rerun.

    Two ways a drop shows up: the connection is refused/reset (the tunnel process died), or the request
    just hangs until it times out (the tunnel process is alive but its link is dead). A timeout is only
    treated as a drop if a short health probe of the server also fails, so a genuinely slow reply still
    raises a timeout as before. While down, the server is probed every poll_s seconds and the request is
    resent only once a probe succeeds."""

    def __init__(self, max_wait_s: float = 12 * 3600, poll_s: float = 30, probe_timeout_s: float = 10, **kw):
        super().__init__(**kw)
        self.max_wait_s, self.poll_s, self.probe_timeout_s = max_wait_s, poll_s, probe_timeout_s

    def _alive(self, request: httpx.Request) -> bool:
        try:
            httpx.get(str(request.url.copy_with(path="/", query=None)), timeout=self.probe_timeout_s)
            return True
        except httpx.HTTPError:
            return False

    def handle_request(self, request: httpx.Request) -> httpx.Response:
        waited = 0.0
        while True:
            try:
                return super().handle_request(request)
            except (*_DOWN, httpx.TimeoutException) as e:
                if isinstance(e, httpx.TimeoutException) and self._alive(request):
                    raise                                  # server is up, the reply is just slow
                print(f"[llm] server unreachable ({type(e).__name__}); waiting for it to come back ...",
                      file=sys.stderr, flush=True)
                while True:
                    if waited >= self.max_wait_s:
                        raise
                    time.sleep(self.poll_s)
                    waited += self.poll_s
                    if self._alive(request):
                        print(f"[llm] server is back after {waited / 60:.1f} min; resending the same request",
                              file=sys.stderr, flush=True)
                        break
                    if waited % 600 < self.poll_s:
                        print(f"[llm] still waiting ({waited / 60:.0f} min)", file=sys.stderr, flush=True)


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
                             max_retries=cfg.max_retries,
                             http_client=DefaultHttpxClient(transport=WaitForServer(cfg.wait_for_server_s)))
        self.usage = Usage()

    def chat(self, role: str, system: str, user: str, max_tokens: int | None = None,
             response_format: dict | None = None) -> str:
        start = time.perf_counter()
        extra = {}
        if response_format:
            extra["response_format"] = response_format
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
        js = inline_refs(schema.model_json_schema())
        # Show the model a filled-in SHAPE, not the raw schema: given the raw schema, models
        # sometimes copy it back ("description": ...) instead of answering.
        system = (system + "\n\nReply with ONE JSON object only, no prose, with exactly this shape "
                  "(replace every <...> with real content):\n" + json.dumps(skeleton(js), ensure_ascii=False))
        fmt = None
        if self.cfg.structured_output:
            # The server constrains decoding to this schema (Ollama/vLLM "structured outputs"),
            # so the reply is always valid JSON with the right keys.
            fmt = {"type": "json_schema", "json_schema": {"name": schema.__name__, "schema": js}}
        last_err = ""
        for _ in range(retries + 1):
            prompt = user if not last_err else (
                f"{user}\n\nYour previous reply was invalid: {last_err}\nReturn corrected JSON only.")
            raw = self.chat(role, system, prompt, max_tokens, response_format=fmt)
            try:
                return schema.model_validate(extract_json(raw))
            except (ValueError, ValidationError) as e:
                last_err = str(e)[:500]
        raise RuntimeError(f"{role}: model did not return valid {schema.__name__}: {last_err}")


def inline_refs(schema: dict) -> dict:
    """Replace every {"$ref": "#/$defs/X"} with the definition itself (simpler for local servers)."""
    defs = schema.get("$defs", {})

    def walk(node):
        if isinstance(node, dict):
            if "$ref" in node:
                return walk(defs[node["$ref"].split("/")[-1]])
            return {k: walk(v) for k, v in node.items() if k != "$defs"}
        if isinstance(node, list):
            return [walk(v) for v in node]
        return node
    return walk(schema)


def skeleton(schema: dict):
    """A JSON example of the expected shape, e.g. {"stem": "<string>", "options": ["<string>", "..."]}."""
    t = schema.get("type")
    if t == "object" or "properties" in schema:
        return {k: skeleton(v) for k, v in schema.get("properties", {}).items()}
    if t == "array":
        return [skeleton(schema.get("items", {})), "..."]
    if "anyOf" in schema:
        return skeleton(next((x for x in schema["anyOf"] if x.get("type") != "null"), {}))
    if t == "integer" and "minimum" in schema and "maximum" in schema:
        return f"<integer {schema['minimum']}-{schema['maximum']}>"
    if "enum" in schema:
        return "<one of: " + " | ".join(map(str, schema["enum"])) + ">"
    if t == "string" and schema.get("description"):
        return f"<{schema['description']}>"
    return f"<{t or 'value'}>"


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


# LaTeX inside JSON strings breaks parsing: "\\text" is read as TAB + "ext", "\\mathbb" is an invalid escape.
# Rule: a backslash that starts a known LaTeX command, or that is not a valid JSON escape, is doubled.
# Valid escapes that are not LaTeX (a real "\\n" newline, "\\u00e9") are left alone.
_LATEX = set("text textbf textit mathrm mathbf mathbb mathcal frac dfrac times theta tau beta nu rho alpha gamma "
             "delta lambda mu sigma phi psi omega pi cdot cdots ldots sqrt sum int begin end left right nabla neq "
             "leq geq approx infty partial vec hat bar dot ddot top matrix bmatrix pmatrix quad qquad in notin "
             "sin cos tan arctan atan exp log det operatorname boldsymbol tilde forall exists to rightarrow "
             "leftarrow mapsto subset subseteq cup cap prime perp parallel circ deg underline overline".split())
_ESC_RE = re.compile(r"\\(u[0-9a-fA-F]{4}|[A-Za-z]+|.)", re.S)


def _fix_escape(m: re.Match) -> str:
    word = m.group(1)
    if word in _LATEX:
        return "\\\\" + word                   # LaTeX command -> keep the backslash literally
    c = word[0]
    if c in '"\\/bfnrt' or (c == "u" and re.fullmatch(r"u[0-9a-fA-F]{4}", word)):
        return m.group(0)                      # a real JSON escape
    return "\\\\" + word                       # anything else (\\R, \\mathscr, \\%) -> literal backslash


def fix_latex_escapes(s: str) -> str:
    return _ESC_RE.sub(_fix_escape, s)

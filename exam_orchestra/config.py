"""Load settings from a YAML file into typed objects.

Every agent reads its model name and temperature from here, so swapping
models (local Gemma, a bigger server model, an API) never touches agent code.
"""
from __future__ import annotations

from pathlib import Path

import yaml
from pydantic import BaseModel, Field


class LLMConfig(BaseModel):
    base_url: str = "http://127.0.0.1:11434/v1"
    api_key: str = "ollama"
    models: dict[str, str] = Field(default_factory=dict)
    temperature: dict[str, float] = Field(default_factory=dict)
    timeout_s: int = 180
    wait_for_server_s: float = 43200  # if the server is unreachable, wait up to this long and resend (see llm.py)
    max_retries: int = 0             # client-side retries on timeout; chat_json already retries bad JSON
    max_tokens: int = 2048           # cap per reply: stops a model that loops forever
    structured_output: bool = True   # server forces replies to match the JSON schema
    reasoning_effort: str | None = "none"  # "none" = no hidden thinking (it ate the token budget); null = model default

    def model_for(self, role: str) -> str:
        if role == "pairwise" and role not in self.models:  # older configs: use the evaluator model
            return self.models["evaluator"]
        return self.models[role]

    def temperature_for(self, role: str) -> float:
        return self.temperature.get(role, 0.0 if role in ("judge", "evaluator", "pairwise") else 0.2)


class EmbeddingConfig(BaseModel):
    backend: str = "bm25"  # "bm25", "dense" or "hybrid"
    model: str = "embeddinggemma"


class VisionConfig(BaseModel):
    enabled: bool = False
    model: str = "gemma4:26b"


class PipelineConfig(BaseModel):
    questions_total: int = 10
    max_revisions: int = 2
    pass_threshold: float = 4.0
    top_k: int = 4
    chunk_chars: int = 1200
    max_concurrency: int = 2


class Settings(BaseModel):
    llm: LLMConfig = Field(default_factory=LLMConfig)
    vision: VisionConfig = Field(default_factory=VisionConfig)
    embeddings: EmbeddingConfig = Field(default_factory=EmbeddingConfig)
    pipeline: PipelineConfig = Field(default_factory=PipelineConfig)


def load_settings(path: str | Path = "configs/default.yaml") -> Settings:
    data = yaml.safe_load(Path(path).read_text(encoding="utf-8")) or {}
    return Settings.model_validate(data)

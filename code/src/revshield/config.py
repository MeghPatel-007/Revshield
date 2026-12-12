"""Paths and model configuration. Values come from the environment; defaults are the Gate 0 empirical picks."""
from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path


def resolve_dataset_dir() -> Path:
    override = os.environ.get("REVSHIELD_DATASET")
    if override:
        return Path(override)
    here = Path(__file__)
    candidates = [
        here.parents[3] / "dataset",  # repo root when packaged as code/src/revshield
        Path.cwd() / "dataset",
        here.parents[2] / "dataset",
    ]
    for cand in candidates:
        if cand.is_dir():
            return cand
    return candidates[0]


@dataclass(frozen=True)
class ModelConfig:
    agent_model: str
    vision_model: str
    fallback_model: str
    base_url: str
    api_key: str | None

    @classmethod
    def from_env(cls) -> "ModelConfig":
        return cls(
            agent_model=os.environ.get("AGENT_MODEL", "minimaxai/minimax-m3.1-flash"),
            vision_model=os.environ.get("VISION_MODEL", "nvidia/nemotron-3.5-super-vl-120b-a12b"),
            fallback_model=os.environ.get("FALLBACK_MODEL", "mistralai/mistral-large-4-1t-a52b"),
            base_url=os.environ.get("NIM_BASE_URL", "https://integrate.api.nvidia.com/v1"),
            api_key=os.environ.get("NVIDIA_API_KEY"),
        )

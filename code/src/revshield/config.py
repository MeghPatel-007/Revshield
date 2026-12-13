"""Paths and model configuration.

Fallback chain (locked): NVIDIA-native operational models first; third-party
endpoints last. Minimax/Mistral removed from active priority (NIM degraded).
429/5xx/timeout/empty/malformed responses step down the chain in agent.py.
"""
from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path

DEGRADED_MODELS = {"minimaxai/minimax-m3.1-flash", "mistralai/mistral-large-4-1t-a52b"}
DEFAULT_CHAIN = [
    "nvidia/nemotron-3.5-lightning-30b-a3b",
    "nvidia/nemotron-3-ultra-550b-a55b",
    "moonshotai/kimi-k3.1-pro",
    "z-ai/glm-5.3-flash",
    "nvidia/nemotron-3.5-super-vl-120b-a12b",
]


def resolve_dataset_dir() -> Path:
    override = os.environ.get("REVSHIELD_DATASET")
    if override:
        return Path(override)
    here = Path(__file__)
    candidates = [
        here.parents[3] / "dataset",
        Path.cwd() / "dataset",
        here.parents[2] / "dataset",
    ]
    for cand in candidates:
        if cand.is_dir():
            return cand
    return candidates[0]


def model_chain() -> list[str]:
    raw = os.environ.get("MODEL_CHAIN", "")
    chain = [s.strip() for s in raw.split(",") if s.strip()] if raw else list(DEFAULT_CHAIN)
    # Degraded endpoints never enter the active chain, wherever env puts them.
    chain = [m for m in chain if m not in DEGRADED_MODELS]
    agent_model = os.environ.get("AGENT_MODEL", "")
    if agent_model and agent_model not in DEGRADED_MODELS and agent_model not in chain:
        chain.insert(0, agent_model)
    return chain or list(DEFAULT_CHAIN)


@dataclass(frozen=True)
class ModelConfig:
    agent_model: str
    vision_model: str
    fallback_model: str
    chain: list[str]
    base_url: str
    api_key: str | None
    per_case_request_cap: int = 40

    @classmethod
    def from_env(cls) -> "ModelConfig":
        chain = model_chain()
        vision = os.environ.get("VISION_MODEL", "")
        if not vision or vision in DEGRADED_MODELS:
            vision = "nvidia/nemotron-3.5-super-vl-120b-a12b" if "nvidia/nemotron-3.5-super-vl-120b-a12b" in chain else chain[0]
        return cls(
            agent_model=chain[0],
            vision_model=vision,
            fallback_model=chain[1] if len(chain) > 1 else chain[0],
            chain=chain,
            base_url=os.environ.get("NIM_BASE_URL", "https://integrate.api.nvidia.com/v1"),
            api_key=os.environ.get("NVIDIA_API_KEY"),
            per_case_request_cap=int(os.environ.get("PER_CASE_REQUEST_CAP", "40")),
        )

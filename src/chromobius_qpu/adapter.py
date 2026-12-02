"""chromobius adapter backed by https://qpu.uuidna.com/api/mcp."""

from __future__ import annotations

from typing import Any
from .mcp_client import call_tool

REPOSITORY = "chromobius"


def quantumlib_metadata(endpoint: str | None = None) -> dict[str, Any]:
    return call_tool("quantumlib", {"repository": REPOSITORY, "documentation": True}, endpoint=endpoint)


def steane_correction(endpoint: str | None = None) -> dict[str, Any]:
    return call_tool("algorithm", {"name": "steane"}, endpoint=endpoint)


def willow_processor(endpoint: str | None = None) -> dict[str, Any]:
    return call_tool("processor", {"name": "Willow"}, endpoint=endpoint)


def repetition_code(p: float = 0.1, endpoint: str | None = None) -> dict[str, Any]:
    return call_tool("quantum-error-correction", {"code": "bit_flip", "channel": "bit_flip", "p": p}, endpoint=endpoint)

"""Generate / source b-roll clips that match the script beats (4090)."""

from __future__ import annotations

from ..state import ContentState


def broll(state: ContentState) -> dict:
    # TODO: segment script into beats, generate or retrieve a clip per beat
    # (local diffusion video model, or a stock/library lookup).
    clips = [
        {"kind": "broll", "path": "data/broll_00.mp4", "meta": {"beat": 0}},
    ]
    return {"broll": clips}

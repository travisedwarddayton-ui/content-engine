"""Synthesize narration audio from the approved script (runs on the 4090)."""

from __future__ import annotations

from ..state import ContentState


def voiceover(state: ContentState) -> dict:
    # TODO: local TTS (e.g. XTTS / Piper) on GPU -> write wav to data/.
    asset = {
        "kind": "voiceover",
        "path": "data/voiceover.wav",
        "meta": {"engine": "stub", "chars": len(state.get("script", ""))},
    }
    return {"voiceover": asset}

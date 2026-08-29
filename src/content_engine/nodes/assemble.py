"""Mux voiceover + b-roll into the final cut."""

from __future__ import annotations

from ..state import ContentState


def assemble(state: ContentState) -> dict:
    # TODO: ffmpeg/moviepy timeline — align b-roll beats to voiceover timestamps,
    # add captions, intro/outro.
    clips = state.get("broll", [])
    asset = {
        "kind": "final",
        "path": "data/final.mp4",
        "meta": {"clips": len(clips), "has_audio": bool(state.get("voiceover"))},
    }
    return {"final_video": asset}

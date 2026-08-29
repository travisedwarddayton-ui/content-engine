"""Publish the final cut (or stage it for manual upload)."""

from __future__ import annotations

from ..state import ContentState


def publish(state: ContentState) -> dict:
    # TODO: YouTube Data API upload with title/description/tags/thumbnail,
    # or drop into a review folder for manual approval first.
    final = state.get("final_video", {})
    return {"publish_url": f"file://{final.get('path', 'data/final.mp4')}"}

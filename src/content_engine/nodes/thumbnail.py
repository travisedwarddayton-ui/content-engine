"""Generate the click-through thumbnail (4090)."""

from __future__ import annotations

from ..state import ContentState


def thumbnail(state: ContentState) -> dict:
    # TODO: local image model -> thumbnail with title overlay; A/B variants later.
    asset = {
        "kind": "thumbnail",
        "path": "data/thumbnail.png",
        "meta": {"title": state.get("topic", "")},
    }
    return {"thumbnail": asset}

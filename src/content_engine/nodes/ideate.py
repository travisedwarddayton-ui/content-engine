"""Pick the next video idea aimed at SMBs adopting agentic AI."""

from __future__ import annotations

from ..state import ContentState


def ideate(state: ContentState) -> dict:
    # TODO: pull from YouTube trends + competitor channels + your own backlog,
    # then have an LLM rank by buying-intent for SMB data/AI owners.
    topic = state.get("topic") or "How a 5-person business automates its data pipeline with agents"
    return {
        "topic": topic,
        "angle": "Concrete, no-hype: show a real agentic workflow end to end.",
        "audience": "Owners/operators of SMBs who want AI but lack a data team.",
        "script_revision": 0,
        "errors": [],
    }

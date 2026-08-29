"""Draft (or revise) the narration script for the chosen topic."""

from __future__ import annotations

from ..state import ContentState


def script(state: ContentState) -> dict:
    rev = state.get("script_revision", 0)
    notes = state.get("review_notes", "")

    # TODO: call local LLM on the 4090. On a revision, feed `notes` back in so
    # the model fixes exactly what the review flagged rather than rewriting.
    prefix = "[revised] " if rev > 0 and notes else ""
    draft = f"{prefix}Script for: {state.get('topic', 'untitled')}\n(angle: {state.get('angle','')})"

    return {
        "script": draft,
        "script_revision": rev + 1,
    }

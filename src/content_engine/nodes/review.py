"""Quality gate. Decides whether the script is ready for production.

Returns a verdict the graph routes on: approve -> production,
revise -> back to script with notes, reject -> stop.
"""

from __future__ import annotations

from ..state import ContentState

MAX_REVISIONS = 3


def review(state: ContentState) -> dict:
    rev = state.get("script_revision", 0)

    # TODO: swap for an LLM-judge rubric (hook strength, clarity, CTA, accuracy)
    # and/or a human-in-the-loop interrupt. Stub auto-approves to keep flow runnable,
    # but caps revisions so a bad loop can't spin forever.
    if rev >= MAX_REVISIONS:
        return {"verdict": "approve", "review_notes": "max revisions reached; shipping."}

    return {"verdict": "approve", "review_notes": ""}

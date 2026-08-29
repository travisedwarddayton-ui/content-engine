"""Shared state passed between every node in the content graph.

One idea flows through the whole pipeline as a single mutable state object.
Nodes read what they need and write their output back; the graph wiring in
``graph.py`` decides ordering and the review feedback loop.
"""

from __future__ import annotations

from typing import Literal, Optional, TypedDict

# Where the pipeline can pause for a human (or a model gate) before continuing.
ReviewVerdict = Literal["approve", "revise", "reject"]


class Asset(TypedDict, total=False):
    """A produced artifact on disk (voiceover wav, b-roll clip, thumbnail)."""

    kind: Literal["voiceover", "broll", "thumbnail", "final"]
    path: str
    meta: dict


class ContentState(TypedDict, total=False):
    # --- ideate ---
    topic: str                      # one-line hook / working title
    angle: str                      # the positioning spin for SMB + agentic-AI
    audience: str                   # who this video is for

    # --- script ---
    script: str                     # full narration script
    script_revision: int            # bumped each time we loop back from review

    # --- review gate ---
    verdict: ReviewVerdict
    review_notes: str               # feedback fed back into the script node

    # --- production (4090) ---
    voiceover: Asset
    broll: list[Asset]
    thumbnail: Asset

    # --- assembly + publish ---
    final_video: Asset
    publish_url: Optional[str]

    # --- bookkeeping ---
    errors: list[str]

"""The content engine as a LangGraph.

Flow:

    ideate -> script -> review --(approve)--> voiceover -> broll
                          |  ^                                  |
                  (revise)|  |(notes)                           v
                          |  +-- back to script           thumbnail
                          |                                     |
                  (reject)+------------------> END              v
                                                            assemble -> publish -> END

The review node is the one branch point: it either ships the script to
production, loops back for a revision, or kills the run.
"""

from __future__ import annotations

from langgraph.graph import StateGraph, END

from .state import ContentState
from . import nodes


def _route_after_review(state: ContentState) -> str:
    verdict = state.get("verdict", "approve")
    if verdict == "approve":
        return "voiceover"
    if verdict == "revise":
        return "script"
    return END  # reject


def build_graph():
    g = StateGraph(ContentState)

    g.add_node("ideate", nodes.ideate)
    g.add_node("script", nodes.script)
    g.add_node("review", nodes.review)
    g.add_node("voiceover", nodes.voiceover)
    g.add_node("broll", nodes.broll)
    g.add_node("thumbnail", nodes.thumbnail)
    g.add_node("assemble", nodes.assemble)
    g.add_node("publish", nodes.publish)

    g.set_entry_point("ideate")
    g.add_edge("ideate", "script")
    g.add_edge("script", "review")
    g.add_conditional_edges(
        "review",
        _route_after_review,
        {"voiceover": "voiceover", "script": "script", END: END},
    )

    # production fan-out: voiceover -> broll -> thumbnail -> assemble
    g.add_edge("voiceover", "broll")
    g.add_edge("broll", "thumbnail")
    g.add_edge("thumbnail", "assemble")
    g.add_edge("assemble", "publish")
    g.add_edge("publish", END)

    return g.compile()

"""Smoke-run the content graph end to end with stub nodes.

    PYTHONPATH=src python run.py "your topic here"
"""

import sys

from content_engine import build_graph


def main() -> None:
    topic = sys.argv[1] if len(sys.argv) > 1 else ""
    app = build_graph()
    initial = {"topic": topic} if topic else {}
    final = app.invoke(initial)

    print("topic    :", final.get("topic"))
    print("revisions:", final.get("script_revision"))
    print("verdict  :", final.get("verdict"))
    print("voiceover:", final.get("voiceover", {}).get("path"))
    print("broll    :", [c.get("path") for c in final.get("broll", [])])
    print("thumbnail:", final.get("thumbnail", {}).get("path"))
    print("final    :", final.get("final_video", {}).get("path"))
    print("published:", final.get("publish_url"))


if __name__ == "__main__":
    main()

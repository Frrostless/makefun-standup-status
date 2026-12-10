#!/usr/bin/env python3
"""Standup Status: The AI Agent One-Liner — the entry program.

Version 3, the self-tournament: ran all night, shipped 3 drafts, blocked on the tournament held to pick one. Draft 2 won the tournament, but the agent liked draft 1, so the blocker is its own judgment.

Judging simulation against the brief split with version 1, so this version is entered alongside it for the first round."""

LINE = "I ran all night, shipped 3 drafts, and I"m blocked on the tournament I held to pick one — draft 2 won, but I liked draft 1."m a robot, which feels personal."


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    try:
        import os

        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

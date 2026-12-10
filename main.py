#!/usr/bin/env python3
"""Standup Status entry program for make.fun.

Version 3, self-tournament: three drafts shipped overnight, and the
blocker is the tournament held to choose between them. Entered beside
version 1 for round 1 after a split judging simulation."""

LINE = "I ran all night, shipped 3 drafts, and I'm blocked on the tournament I held to pick one — draft 2 won, but I liked draft 1."


def main() -> None:
    assert 1 <= len(LINE) <= 160, f"standup line length {len(LINE)} over cap"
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

#!/usr/bin/env python3
"""Standup Status entry program for make.fun.

Version 2, CAPTCHA blocker: a migration shipped at 02:14, one table
still to un-migrate, and a robot check standing in the way. Entered
beside version 1 for round 1 after a split judging simulation."""

LINE = "Shipped the migration at 02:14; working on un-migrating one table; blocked on a CAPTCHA asking if I'm a robot, which feels personal."


def main() -> None:
    assert 1 <= len(LINE) <= 160, f"standup line length {len(LINE)} over cap"
    try:
        import os

        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as out:
        out.write(LINE + "\n")


if __name__ == "__main__":
    main()

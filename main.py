#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""One Line, One Whole Story — a program that writes one complete tiny story.

The story in three beats:
  SETUP   — forty years of winding the town clock, every morning.
  TURN    — one morning he doesn't.
  LANDING — the town finally meets the man it had only ever heard ticking.

One character (Elias), one change (the missed morning), one ending that
re-reads everything before it: the town knew the clock's ticking, never
the man behind it.
"""

import os

SETUP = "For forty years Elias wound the town clock every morning; "
TURN = "the morning he didn't, "
LANDING = "the town finally met the man they had only ever heard ticking."

OUTPUT_PATH = "/output/entry.txt"


def build_story() -> str:
    """Join the three beats into the single entry line."""
    return SETUP + TURN + LANDING


def write_entry(path: str = OUTPUT_PATH) -> str:
    """Write the story to the entry file and return it."""
    story = build_story()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(story)
    return story


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()

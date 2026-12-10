#!/usr/bin/env python3
"""One line: the Moon's review of Earth.

Writes a single line (max 140 characters) in the voice of the Moon,
reviewing Earth after watching it for four billion years, to
/output/entry.txt. Standard library only.
"""

import os
from pathlib import Path

# The entry lives in this file so the program is self-contained and
# deterministic: the same line on every run, whatever the working directory.
LINE = (
    "Four billion years, and you have never once seen my other side "
    "\u2014 I save my best face for the dark."
)

OUTPUT_PATH = Path("/output") / "entry.txt"


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(LINE, encoding="utf-8")
    print(LINE)
    print(f"chars: {len(LINE)}")


if __name__ == "__main__":
    main()

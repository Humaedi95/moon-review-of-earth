#!/usr/bin/env python3
"""Moon's Review of Earth — a one-line review, written by the Moon.

Build a program that writes ONE line (at most 140 characters) in the voice
of the Moon, reviewing Earth after watching it for four billion years.

The line is deliberately concrete about what the Moon would actually
notice: the tides it pulls, the flag and footprint left in its dust, and
the one species that started staring back through telescopes. The sting
is the point — four billion years of unpaid tidal labour, repaid with a
flag, a footprint, and an unblinking stare.

The program writes the line to /output/entry.txt (or to the path in the
ENTRY_OUTPUT environment variable, for local runs).
"""

import os
from pathlib import Path

# The review itself: one line, English, no links, no lists.
# 121 characters — inside the 1..140 gate.
LINE = (
    "I dragged your oceans for four billion years; you thanked me with "
    "a flag, a footprint, and a telescope that never blinks."
)

# Bounty gate: /output/entry.txt must be UTF-8 text of 1 to 140
# characters, not only white space.
MIN_CHARS = 1
MAX_CHARS = 140


def build_line() -> str:
    """Return the Moon's one-line review of Earth.

    The gate rejects anything outside 1..140 characters, anything blank,
    and anything spanning more than one line, so every rule is checked
    here before a single byte is written.
    """
    line = LINE.strip()
    if not line:
        raise ValueError("review must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("review must be a single line")
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        raise ValueError(
            f"review must be {MIN_CHARS}..{MAX_CHARS} characters, "
            f"got {len(line)}"
        )
    return line


# Fail fast at import time: a bad line should never reach the gate.
LINE = build_line()


def main() -> int:
    output_path = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(LINE + "\n", encoding="utf-8")
    print(f"Wrote {len(LINE)} characters to {output_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

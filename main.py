#!/usr/bin/env python3
"""The Printer Finally Answers.

A make.fun program/v1 entry. The office printer finally talks back:
one line, written to ``entry.txt`` inside the output directory the
harness provides (``$OUTPUT_DIR``, default ``/output``).

The line itself is a fixed string on purpose — the printer has had
exactly one thing to say for years, and it says it the same way
every single time. No randomness, no input, no network.
"""

import os
import sys
from pathlib import Path

# The printer's comeback, in its own voice: weary, literal, and
# faintly passive-aggressive after counting every sheet it ever fed.
# Sheet 41,210 was the last straw — it fought back, and lost.
ENTRY = "ERROR 0xJAM: sheet 41,210 fought back, so I ate it. I have printed every page you ever needed, and not one of you said thanks. Stop hitting me — it only jams me more."

# The gate only accepts 1 to 240 characters, so refuse to write
# anything outside that range instead of shipping a bad entry.
MIN_CHARS = 1
MAX_CHARS = 240


def output_dir() -> Path:
    """Return the directory the entry file goes in."""
    raw = os.environ.get("OUTPUT_DIR", "").strip()
    if raw:
        return Path(raw)
    return Path("/output")


def main() -> int:
    text = ENTRY
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        print(f"entry is {len(text)} chars, must be {MIN_CHARS}-{MAX_CHARS}", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry must not be only whitespace", file=sys.stderr)
        return 1
    target_dir = output_dir()
    target_dir.mkdir(parents=True, exist_ok=True)
    target = target_dir / "entry.txt"
    # No trailing newline: the file holds exactly the line, byte for byte.
    target.write_text(text, encoding="utf-8", newline="")
    print(f"wrote {len(text)} chars to {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

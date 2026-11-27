#!/usr/bin/env python3
"""Write the printer's comeback line to /output/entry.txt.

The output directory comes from the OUTPUT_DIR environment variable
(default: /output). The entry is one line, the office printer's own
comeback to the paper jams, the cryptic error codes and the thumping:
a weary, literal machine that has counted every sheet it ever fed.
"""

import os
import sys

ENTRY = (
    "ERROR 0xJAM: sheet 41,210 fought back, so I ate it. "
    "I have printed every page you ever needed, and not one of you "
    "said thanks. Stop hitting me — it only jams me more."
)

MAX_CHARS = 240


def validate(text: str) -> None:
    """Fail hard unless the entry is a single valid line."""
    if not text:
        raise ValueError("entry is empty")
    if text.strip() == "":
        raise ValueError("entry is only whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(text)} characters, over the {MAX_CHARS} limit"
        )
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text != text.rstrip("\n"):
        raise ValueError("entry must not end with a newline")


def main() -> int:
    validate(ENTRY)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(ENTRY)
    # Verify what landed on disk is exactly the entry, byte for byte.
    with open(path, "rb") as fh:
        written = fh.read()
    if written != ENTRY.encode("utf-8"):
        raise ValueError("written file does not match the entry")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (ValueError, OSError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        sys.exit(1)

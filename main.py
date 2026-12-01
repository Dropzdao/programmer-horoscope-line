#!/usr/bin/env python3
"""Write the funniest one-line programmer horoscope to /output/entry.txt.

No dependencies, no network. The entry is validated before it is written
and verified again after: 1-159 characters, not only whitespace, and no
trailing newline, per the competition gate.
"""

import os
import sys

ENTRY = "Mercury enters your deploy pipeline: a reviewer will bless your code at 4:59pm, then ask for one small change that rewrites your weekend."


def validate(text: str) -> str | None:
    """Return an error message if the entry breaks the gate, else None."""
    if not 1 <= len(text) <= 159:
        return f"entry is {len(text)} characters, must be 1-159"
    if not text.strip():
        return "entry is only whitespace"
    if text.endswith("\n"):
        return "entry ends with a newline"
    return None


def main() -> int:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    path = os.path.join(output_dir, "entry.txt")

    error = validate(ENTRY)
    if error is not None:
        print(f"invalid entry: {error}", file=sys.stderr)
        return 1

    os.makedirs(output_dir, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)

    # Verify the file on disk is byte-for-byte the entry.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != ENTRY:
        print("written file does not match the entry", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

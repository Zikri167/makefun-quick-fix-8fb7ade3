#!/usr/bin/env python3
"""Write one cheerful status line about a quick fix that grew up."""

import os
import sys
from pathlib import Path

ENTRY = (
    "Quick fix shipped! The temporary workaround now answers to Gerald, "
    "has a vet visit Thursday, and a birthday I apparently host. "
    "Three days in, removing him would be cruelty."
)


def output_path() -> Path:
    explicit = os.environ.get("ENTRY_OUTPUT")
    if explicit:
        return Path(explicit)
    directory = os.environ.get("OUTPUT_DIR")
    if directory:
        return Path(directory) / "entry.txt"
    return Path("/output/entry.txt")


def main() -> int:
    text = " ".join(ENTRY.split())
    if not text:
        print("entry must not be only white space", file=sys.stderr)
        return 1
    if not 1 <= len(text) <= 280:
        print(f"entry length {len(text)} outside 1-280", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("entry must be a single line", file=sys.stderr)
        return 1
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(text, encoding="utf-8")
    print(f"wrote {len(text)} chars to {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

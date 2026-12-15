#!/usr/bin/env python3
"""Entry for Quick Fix, Three Days Later: one proud status line."""

import os
from pathlib import Path

ENTRY = (
    "Ticket closed: 'button 2px off.' Fix: rebuilt the whole app around a "
    "perfectly centered button. No complaints in three days, mostly because nobody can log in."
)


def output_path() -> Path:
    explicit = os.environ.get("ENTRY_OUTPUT")
    if explicit:
        return Path(explicit)
    output_dir = os.environ.get("OUTPUT_DIR")
    if output_dir:
        return Path(output_dir) / "entry.txt"
    return Path("/output/entry.txt")


def main() -> None:
    line = ENTRY.strip()
    if "\n" in line or not 1 <= len(line) <= 280:
        raise ValueError(f"entry must be one line of 1-280 chars, got {len(line)}")
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

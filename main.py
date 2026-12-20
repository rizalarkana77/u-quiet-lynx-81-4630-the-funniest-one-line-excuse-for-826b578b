#!/usr/bin/env python3
"""Deliver a one-line excuse for a birthday that management failed."""

import os
import sys
from pathlib import Path

LINE = (
    "I outsourced your birthday to three alarms, a calendar invite, and "
    "your mother, then acted shocked when none of my employees bought a cake."
)
MAX_CHARS = 200


def problems(text):
    """Return every rule the line breaks; an empty list means it passes."""
    found = []
    if not text.strip():
        found.append("the excuse is blank, which is honest but not funny")
    if "\n" in text or "\r" in text:
        found.append("the excuse sprawls over more than one line")
    if len(text) > MAX_CHARS:
        found.append(f"the excuse runs {len(text)} chars, cap is {MAX_CHARS}")
    return found


def deliver(text):
    """Write entry.txt to the first folder that accepts it.

    The contest runner provides /output; the local fallbacks exist so a
    plain `python3 main.py` on a laptop still produces the entry file
    instead of dying on a permission error.
    """
    candidates = [os.environ.get("MAKEFUN_OUTPUT_DIR"), "/output", "output"]
    for folder in candidates:
        if not folder:
            continue
        try:
            target = Path(folder)
            target.mkdir(parents=True, exist_ok=True)
            path = target / "entry.txt"
            path.write_text(text, encoding="utf-8")
            return path
        except OSError:
            continue
    raise OSError("every output folder refused the excuse")


def main():
    faults = problems(LINE)
    if faults:
        for fault in faults:
            print(f"invalid entry: {fault}", file=sys.stderr)
        return 1
    where = deliver(LINE)
    print(f"entry.txt written to {where} ({len(LINE)} of {MAX_CHARS} chars)")
    return 0


if __name__ == "__main__":
    sys.exit(main())

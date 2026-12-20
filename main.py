#!/usr/bin/env python3
"""The Funniest One-Line Excuse for Forgetting a Birthday — writes the entry line to /output/entry.txt."""

import os
import sys

LINE = "I remembered your birthday at 2 a.m., felt very proud, went back to sleep, and my brain filed the whole thing under 'handled.'"
MAX_CHARS = 200


def main() -> int:
    if not LINE.strip() or "\n" in LINE or len(LINE) > MAX_CHARS:
        raise ValueError("entry must be one non-empty line within the cap")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(LINE)
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(LINE)
    print(f"wrote {len(LINE)} chars to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""Birthday excuse entry: validate one funny line and save it as entry.txt."""

import os
import sys

ENTRY = (
    "I bought you a card in March, hid it somewhere safe, and now it's in "
    "witness protection with my spare keys and every good intention."
)
CHARACTER_LIMIT = 200


def check_entry(text: str) -> None:
    # Guard the three rules the competition cares about: present, one
    # line, and short enough that the joke lands before the cap does.
    if not text.strip():
        raise ValueError("entry is empty")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must stay on one line")
    if len(text) > CHARACTER_LIMIT:
        raise ValueError(f"entry is {len(text)} chars, limit is {CHARACTER_LIMIT}")


def save_entry(text: str) -> str:
    preferred = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    for folder in (preferred, "output"):
        try:
            os.makedirs(folder, exist_ok=True)
            destination = os.path.join(folder, "entry.txt")
            with open(destination, "w", encoding="utf-8") as handle:
                handle.write(text)
            return destination
        except OSError:
            continue
    raise OSError("could not write entry.txt anywhere")


def main() -> int:
    check_entry(ENTRY)
    destination = save_entry(ENTRY)
    print(f"saved {len(ENTRY)} characters to {destination}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

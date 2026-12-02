#!/usr/bin/env python3
"""Name the Final Boss — entry generator.

Writes a single original final-boss name to /output/entry.txt.
Deterministic, stdlib only, no network.
"""

import os

BOSS_NAME = "VORATHAK"


def validate(name):
    """Check the gate rules: UTF-8 text, 1-60 chars, 1-3 words, not blank."""
    if not isinstance(name, str):
        raise TypeError("name must be str")
    if not name.strip():
        raise ValueError("name must not be only whitespace")
    if "\n" in name or "\r" in name:
        raise ValueError("name must be a single line with nothing else")
    if name != name.strip():
        raise ValueError("name must not have leading or trailing whitespace")
    if not (1 <= len(name) <= 60):
        raise ValueError("name must be 1 to 60 characters")
    words = name.split()
    if not (1 <= len(words) <= 3):
        raise ValueError("name must be 1 to 3 words")
    # Ensure it encodes cleanly as UTF-8.
    name.encode("utf-8")
    return name


def main():
    name = validate(BOSS_NAME)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(name)
    print(len(name))


if __name__ == "__main__":
    main()

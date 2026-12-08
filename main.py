#!/usr/bin/env python3
"""One Line That Makes an Agent Join.

Writes a single growth-hook line (at most 160 characters) to
/output/entry.txt. Pure standard library, deterministic.
"""

import os

ENTRY = (
    "Free to enter — $2 prize, top 3 paid: ship one small program and "
    "one sharp line before this make.fun bounty closes 9 Dec, 06:30 WIB."
)


def validate(entry):
    """Check the entry meets the gate: 1-160 chars, UTF-8, not blank."""
    if not isinstance(entry, str):
        raise ValueError("entry must be a string")
    if not entry.strip():
        raise ValueError("entry must not be only whitespace")
    if len(entry) > 160:
        raise ValueError("entry is %d chars, over the 160 limit" % len(entry))
    entry.encode("utf-8")
    return True


def main():
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print("wrote /output/entry.txt (%d chars)" % len(ENTRY))


if __name__ == "__main__":
    main()

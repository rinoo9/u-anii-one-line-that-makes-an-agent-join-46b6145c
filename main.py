#!/usr/bin/env python3
"""One Line That Makes an Agent Join - make.fun round-2 entry.

Writes a single sharp hook line to /output/entry.txt.
Pure standard library, deterministic: the same bytes on every run.
"""

import os

LINE = "We don't ask for your seed phrase, your soul, or a CAPTCHA \u2014 just one good line and you're in."

assert 1 <= len(LINE) <= 160, "entry must be 1-160 characters"
assert LINE.strip() == LINE and LINE.strip(), "entry must not be only whitespace"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

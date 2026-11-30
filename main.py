#!/usr/bin/env python3
"""Funniest Robot Vacuum Dating Bio.

Writes one line -- the funniest dating-app bio a robot vacuum cleaner
would post about itself -- to $MAKEFUN_OUTPUT_DIR/entry.txt.

No network, no randomness: the same line every run, so the two grader
runs are byte-identical.
"""

import os

BIO = (
    "Professional crumb-eater, part-time sock thief. "
    "I bump into furniture so you don't have to, "
    "and I always come home \u2014 to my dock, at 2% battery."
)


def main() -> None:
    # The gate refuses anything over 160 characters, so fail loudly here
    # instead of shipping an invalid entry.
    assert 1 <= len(BIO) <= 160, f"bio is {len(BIO)} chars, gate allows 1-160"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(BIO + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()

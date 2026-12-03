#!/usr/bin/env python3
"""One-Star Review, Written by the Cat.

Writes a single one-star review, in the voice of a house cat, of its
owner's work-from-home setup, to $MAKEFUN_OUTPUT_DIR/entry.txt
(falling back to /output, then to a local out/ directory).

Deterministic, stdlib only, no network, no arguments, exit 0.
"""

import os
import sys

REVIEW = (
    "One star. The standing desk stole my lap and the video calls stole "
    "my naps. I shredded his meeting notes. Would not recommend."
)


def output_dir():
    """Resolve the output directory, preferring MAKEFUN_OUTPUT_DIR."""
    for candidate in (
        os.environ.get("MAKEFUN_OUTPUT_DIR"),
        "/output",
        os.path.join(os.getcwd(), "out"),
    ):
        if not candidate:
            continue
        try:
            os.makedirs(candidate, exist_ok=True)
            probe = os.path.join(candidate, ".write-test")
            with open(probe, "w", encoding="utf-8") as f:
                f.write("ok")
            os.remove(probe)
            return candidate
        except OSError:
            continue
    return None


def main():
    text = REVIEW.strip()
    if not (1 <= len(text) <= 130) or not text.strip():
        print("review fails the gate (1-130 chars)", file=sys.stderr)
        return 1
    directory = output_dir()
    if directory is None:
        print("no writable output directory", file=sys.stderr)
        return 1
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())

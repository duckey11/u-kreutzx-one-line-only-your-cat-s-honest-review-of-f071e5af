#!/usr/bin/env python3
"""One Line Only: Your Cat's Honest Review of You.

Writes a single-line honest review, in the cat's voice, to /output/entry.txt.
Deterministic, stdlib only, no network, no randomness, no external input.
"""

import os

ENTRY = "You warm my laptop for eight hours a day, then act shocked when I sit on your hands to claim it."


def main() -> None:
    output_dir = "/output"
    if not os.path.isdir(output_dir):
        os.makedirs(output_dir, exist_ok=True)
        os.chmod(output_dir, 0o755)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()

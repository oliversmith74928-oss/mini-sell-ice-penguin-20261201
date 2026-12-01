"""Sell ice to a penguin in one line.

Writes the single pitch line to
``os.environ["MAKEFUN_OUTPUT_DIR"]/entry.txt``.
Python standard library only; deterministic output.
"""

import os

ENTRY = (
    "Forget the glacier \u2014 this is hand-cut Antarctic ice, cubed, "
    "lightly salted with sea mist, delivered to your rookery in a "
    "velvet-lined cooler, and only twelve penguins on Earth get a box."
)


def main():
    # The gate requires 1-199 characters of non-whitespace UTF-8 text.
    assert 1 <= len(ENTRY) <= 199, len(ENTRY)
    assert ENTRY.strip()
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()

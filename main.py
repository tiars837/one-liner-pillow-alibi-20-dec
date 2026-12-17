#!/usr/bin/env python3
"""The Pillow's Alibi: write one funny line to /output/entry.txt."""

import os
import shutil

LINE = (
    "I didn't make him late \u2014 he flipped me to the cold side at 3 a.m., "
    "so I kept him on the warm-side revenge tour until 8:47."
)


def clear_contents(folder):
    """Empty a folder without removing the folder itself (it may be mounted)."""
    os.makedirs(folder, exist_ok=True)
    for name in os.listdir(folder):
        path = os.path.join(folder, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.remove(path)


def main():
    assert 1 <= len(LINE) <= 160, "line must fit the 1-160 character gate"
    assert LINE.strip(), "line must not be only white space"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    clear_contents(output_dir)
    target = os.path.join(output_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    with open(target, encoding="utf-8") as handle:
        assert handle.read() == LINE, "entry.txt did not round-trip"


if __name__ == "__main__":
    main()

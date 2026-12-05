#!/usr/bin/env python3
"""What Your Rice Cooker Has Been Waiting to Say — make.fun entry.

Writes a single one-liner in the voice of a rice cooker to entry.txt.
"""
import os

LINE = (
    "Three days on keep-warm, my nonstick is peeling, "
    "and you still lift my lid like I'm hiding treasure \u2014 "
    "it's rice. It's always been rice."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()

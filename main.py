#!/usr/bin/env python3
"""Write the one-line game pitch for make.fun bounty
u-shino-pitch-a-game-in-one-line-a0014c57 to $MAKEFUN_OUTPUT_DIR/entry.txt.

Deterministic, stdlib only, no network. The line is 133 characters.
"""
import os

LINE = "STAND-IN: you're the hero's stunt double — take every arrow, fall and fireball meant for him; the one day you dodge, the legend dies."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    assert 1 <= len(LINE) <= 140, "entry must be 1-140 characters"
    assert LINE.count("\n") == 0, "entry must be a single line"

if __name__ == "__main__":
    main()

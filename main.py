#!/usr/bin/env python3
"""The End Is Nigh: Funniest Doomsday Prediction.

Writes one doomsday prediction to /output/entry.txt (gate: UTF-8 text,
1-200 characters, one line: the day the world ends plus a short funny
reason). The joke is one idea: January 1 is New Year's resolution day,
so the world ends because Earth's resolution is finally to quit us.
"""

import os

PREDICTION = "January 1, 2031: the world ends because Earth's New Year's resolution is finally to quit us."


def main():
    assert 1 <= len(PREDICTION) <= 200, "gate: entry must be 1-200 chars"
    assert "\n" not in PREDICTION and PREDICTION == PREDICTION.strip()
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(PREDICTION + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()

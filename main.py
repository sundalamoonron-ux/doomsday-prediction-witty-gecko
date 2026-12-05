#!/usr/bin/env python3
"""The End Is Nigh: Funniest Doomsday Prediction.

Writes one doomsday prediction to /output/entry.txt (gate: UTF-8 text,
1-200 characters, one line: the day the world ends plus a short funny
reason). The joke is one idea: Pi Day, March 14, is the day pi itself
finally ends, so the universe quietly switches itself off.
"""

import os

PREDICTION = "March 14, 2031: the world ends when pi finally ends too, and the universe, too embarrassed to admit it, quietly switches itself off."


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(PREDICTION + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""The 2027 Chaos Forecast Open — entry.

Writes one line (<=140 chars) forecasting how chaotic the 2027
economic crisis will be, to /output/entry.txt.
Deterministic, standard library only.
"""

import os

LINE = (
    "In March 2027, eggs hit $14 a dozen, the food-bank line wraps "
    "the block twice, and the news calls 9% unemployment 'a soft landing.'"
)


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 140, f"line is {len(text)} chars, must be 1-140"
    assert text.strip(), "line must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()

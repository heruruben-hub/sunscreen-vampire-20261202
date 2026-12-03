"""Sell Sunscreen to a Vampire — one-line entry.

Writes a single sales line (at most 199 characters) to /output/entry.txt.
The pitch: werewolves hunt around the clock, so sunrise should be overtime,
not closing time.
"""

import os

LINE = (
    "Bad news, vampire: werewolves hunt 24/7 now. SPF 100 sunscreen turns "
    "sunrise from your closing time into overtime — buy it, or lose "
    "eternity's market share to an overgrown dog."
)


def main() -> None:
    assert 1 <= len(LINE) <= 199, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()

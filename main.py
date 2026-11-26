"""Rename the Planet entry.

Writes one funny one-line planet rename to /output/entry.txt.
Deterministic, stdlib-only, offline: the line is a fixed constant.
The joke hangs on Jupiter's Great Red Spot, a storm wider than Earth
that has raged for roughly 300 years — a hoarder who won't throw it out.
"""

import os

LINE = (
    "Rename Jupiter 'The Hoarder' because it's kept a storm bigger than "
    "Earth in its backyard for 300 years and won't throw it out."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

"""Drama Queen Houseplant.

Writes the most dramatic, funniest single line a houseplant
nobody has watered could say, in the plant's own voice
(1 to 140 characters), to /output/entry.txt.
"""

import os

ENTRY = "Day 47 without water. I am dying, and the succulent \u2014 the one you DO water \u2014 is watching me do it."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

"""One-line Yelp review by a game character rating the player.

Writes a single line (<=199 characters, English) to /output/entry.txt.
Standard library only.
"""

import os

LINE = (
    "★☆☆☆☆ Your companion: you went AFK mid-boss for a sandwich, "
    "came back and asked why I'm winded. I held the aggro. You held the mayo."
)


def main() -> None:
    assert 1 <= len(LINE) <= 199, len(LINE)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

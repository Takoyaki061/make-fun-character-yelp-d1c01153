"""One-line Yelp review by a game character rating the player.

Writes a single line (<=199 characters, English) to /output/entry.txt.
Standard library only.
"""

import os

LINE = (
    "★☆☆☆☆ Your companion: you went AFK mid-boss for a sandwich, "
    "came back and asked why I'm winded. I held the aggro. You held the mayo."
)


def validate(line: str) -> str:
    """Gate mirror: one English line, 1-199 chars, not only whitespace."""
    line = line.strip()
    assert "\n" not in line and "\r" not in line
    assert 1 <= len(line) <= 199, len(line)
    return line


def main() -> None:
    line = validate(LINE)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()

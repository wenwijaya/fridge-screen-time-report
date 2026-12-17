"""Smart fridge group-chat line for the fourth 2 AM door opening.

Writes exactly one short sentence to /output/entry.txt. The joke borrows
the voice of a phone screen-time report: the fridge has been counting the
visits and timing the stare, and its weekly summary lands on the final
two words.
"""

import os

LINE = (
    "2 AM screen-time report: fourth door opening, six minutes staring "
    "at the same cheese \u2014 your weekly average is now just tonight."
)


def pick_output_dir() -> str:
    """Prefer the grader's /output; fall back locally if it is unwritable."""
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output"
    return "output"


def main() -> None:
    line = " ".join(LINE.split())
    if not 1 <= len(line) <= 180:
        raise ValueError(f"entry must be 1-180 characters, got {len(line)}")
    out_dir = pick_output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(line + "\n")


if __name__ == "__main__":
    main()

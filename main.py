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


def main() -> None:
    assert 1 <= len(LINE) <= 180, len(LINE)
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()

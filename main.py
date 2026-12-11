"""Restart Required to Update: The Honest One-Line Popup.

Writes one brutally honest restart popup line (<= 199 chars) to
/output/entry.txt for the make.fun program/v1 harness.
"""

import os

LINE = (
    "Restart required to install updates. Your 40 unsaved tabs "
    "\u2014 including the one with the essay due in an hour \u2014 "
    "will not survive. Neither will your will to live. "
    "[Restart now] [Remind me later (lies)]"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

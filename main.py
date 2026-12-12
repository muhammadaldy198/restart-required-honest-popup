# SPDX-License-Identifier: MIT
"""Write the plain-text popup line to /output/entry.txt for the judge gate."""

from pathlib import Path

OUTPUT = Path("/output/entry.txt")
TEXT = "Restart required. Your contract signing is at five. My restart picked four fifty-nine."
# ponytail: one literal line only; the test pins the 199-char gate.
# rev2 (spoken): keep the signing as the stake; the restart owns the minute before it.


def popup_line() -> str:
    return TEXT


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(popup_line(), encoding="utf-8", newline="")


if __name__ == "__main__":
    main()

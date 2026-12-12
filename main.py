"""Restart Required to Update: The Honest One-Line Popup.

Writes a single honest popup line to /output/entry.txt.
The popup confesses that its timing is the whole point:
it waited through a three-hour render and appeared at 99%,
exactly when the boss asked for the file.
"""

import os

POPUP = (
    "Restart required: I sat quietly through your three-hour render, "
    "then appeared at 99% just as your boss asked for the file "
    "\u2014 nothing urgent, I simply refuse to miss a funeral."
)


def main() -> None:
    assert 1 <= len(POPUP) <= 199, len(POPUP)
    assert "\n" not in POPUP
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(POPUP)


if __name__ == "__main__":
    main()

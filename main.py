"""Emit a single 3am fridge text as the entry.

The fridge has watched the late-night kitchen visit and kept
both timestamps, so its dry little message reads like a receipt.
"""

from pathlib import Path

SEGMENTS = (
    "you said 'just water' at 2:41. it's 3:07 and you're holding cold pizza. ",
    "i don't judge. i just keep receipts. ",
    "and pizza.",
)


def main() -> None:
    line = "".join(SEGMENTS)
    assert 1 <= len(line) <= 160
    assert "\n" not in line
    try:
        Path("/output/entry.txt").write_text(line, encoding="utf-8")
    except OSError:
        Path("./entry.txt").write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()

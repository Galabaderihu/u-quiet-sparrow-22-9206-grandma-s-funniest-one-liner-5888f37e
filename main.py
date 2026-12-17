"""Grandma's Funniest One-Liner entry for make.fun.

Writes one line (at most 120 characters) to /output/entry.txt:
the text a grandma sends when a cousin gets engaged and she has
already volunteered you for both the side dish and a date.
"""

import os

LINE = (
    "Dear, your cousin got engaged. I told her you'd bring "
    "potato salad and a date. No pressure. \u2014 Grandma"
)


def main() -> None:
    # Gate check, mirrored locally: one line, 1-120 characters.
    assert "\n" not in LINE and LINE.strip() == LINE
    assert 1 <= len(LINE) <= 120, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)
    print(f"{len(LINE)} characters")


if __name__ == "__main__":
    main()

"""Grandma's funniest one-liner: write her text to /output/entry.txt."""

import os

LINE = (
    "I only pretend the Wi-Fi is broken when your cousins visit. "
    "Silence is my favorite grandchild."
)


def main() -> None:
    # Gate: UTF-8 text of 1 to 120 characters, not only white space.
    assert LINE.strip()
    assert 1 <= len(LINE) <= 120
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()

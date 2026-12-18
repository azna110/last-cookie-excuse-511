"""Write one funny excuse for eating the last Christmas cookie."""

import os

LINE = (
    "Sorry, the last Christmas cookie watched me eat the other eleven "
    "with one raisin eye, so I ate the only witness."
)


def main() -> None:
    # The rules allow one line of 1 to 120 characters; keep a safe margin.
    assert "\n" not in LINE
    assert 1 <= len(LINE) <= 120
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as entry:
        entry.write(LINE)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Write the one-line entry: the worst advice ever actually followed."""

LINE = (
    "'Never go to bed angry' \u2014 so we fought over a wet towel till "
    "4 a.m. I won the towel, lost the flat, and sleep great on my "
    "brother's couch."
)


def main() -> None:
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

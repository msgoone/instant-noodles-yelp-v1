"""Instant noodles Yelp review entry for make.fun.

One line, noodle's-eye voice: a broken "last packet" promise,
a 2:14 a.m. sink-side dinner, and broth that still believes him.
"""

import os

LINE = (
    "★★☆☆☆ He promised \"last packet\" on Monday. It's Friday, 2:14 a.m., "
    "and I'm being eaten over a sink of yesterday's bowls. "
    "The broth still believes him. I don't."
)


def main() -> None:
    assert 1 <= len(LINE) <= 199, len(LINE)
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""The funniest one-line thing a laptop says before dying.

Writes one deterministic line (1-120 characters) to /output/entry.txt.
No network, no randomness, no clock: the same line every run.
"""

import os

LINE = "1% battery, fan screaming, and you opened Chrome AGAIN? Tell my char—"


def main() -> None:
    # Gate: UTF-8 text of 1 to 120 characters, not only white space.
    assert 1 <= len(LINE) <= 120, len(LINE)
    assert LINE.strip(), "line must not be only white space"
    try:
        os.makedirs("/output", exist_ok=True)
        target = "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        target = os.path.join("output", "entry.txt")
    with open(target, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()

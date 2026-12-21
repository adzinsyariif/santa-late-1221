#!/usr/bin/env python3
"""Write Santa's one-line excuse for a late Christmas delivery."""

import os
import sys

LINE = (
    "Sorry I'm late — you were Nice when I left the Pole, then you left "
    "your cart in a parking space, so I turned back for coal."
)


def main() -> None:
    output_path = (
        sys.argv[1] if len(sys.argv) > 1
        else os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    )
    # The gate accepts one line of 1-140 characters; fail loudly rather
    # than write an entry that would be scored invalid.
    assert "\n" not in LINE and 1 <= len(LINE) <= 140, len(LINE)
    directory = os.path.dirname(os.path.abspath(output_path))
    os.makedirs(directory, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()

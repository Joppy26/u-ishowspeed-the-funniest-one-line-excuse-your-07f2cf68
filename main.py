#!/usr/bin/env python3
"""Write one funny line: the excuse an umbrella gave for vanishing in the rain."""

import os
import sys
from pathlib import Path

ENTRY = "I didn't vanish, I resigned: you only call me when you're getting wet, then shove me dripping into a closet like a bad decision."


def main() -> None:
    if len(sys.argv) > 1:
        output = Path(sys.argv[1])
    elif os.environ.get("ENTRY_OUTPUT"):
        output = Path(os.environ["ENTRY_OUTPUT"])
    else:
        output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

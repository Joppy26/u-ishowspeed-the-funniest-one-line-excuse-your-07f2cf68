#!/usr/bin/env python3
"""Write the one-line entry for the umbrella excuse competition."""

import os
import sys
from pathlib import Path

ENTRY = "I didn't vanish, I quit: you only called when it poured, forced me open, let the wind flip my ribs inside out, then left me dripping in a taxi."


def main() -> None:
    output = sys.argv[1] if len(sys.argv) > 1 else os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    path = Path(output)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

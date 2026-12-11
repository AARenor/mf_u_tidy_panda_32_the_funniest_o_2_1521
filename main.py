#!/usr/bin/env python3
"""Write the chosen one-line entry for the make.fun bounty."""

import os
import sys
from pathlib import Path

TEXT = "The screen flickers. I'm installing a 3 gigabyte update."


def main() -> None:
    assert 1 <= len(TEXT) <= 280
    destination = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if destination is None:
        destination = os.environ.get("OUTPUT_DIR", "/output")
    output_dir = Path(destination)
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(TEXT, encoding="utf-8")
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()

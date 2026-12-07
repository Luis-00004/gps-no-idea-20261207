#!/usr/bin/env python3
"""One-line GPS joke: the destination stays two minutes away.

The line is spoken by a GPS unit to a driver who is completely lost:
calm, chirpy, and cheerfully confident while the ETA never moves.
"""

import os
import sys
from pathlib import Path


def main() -> int:
    here = Path(__file__).resolve().parent
    text = (here / "entry.txt").read_text(encoding="utf-8")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text)
    # RULES also names /output/entry.txt as the program's output; write it
    # too when it differs from the env dir, but never let it break the run.
    if os.path.abspath(out_dir) != "/output":
        try:
            os.makedirs("/output", exist_ok=True)
            with open("/output/entry.txt", "w", encoding="utf-8") as f:
                f.write(text)
        except OSError:
            pass
    print(out_path)
    return 0


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""Write the Christmas tree's one-line complaint to entry.txt.

Deterministic and standard-library only; the entry text is fixed.
"""

import os
from pathlib import Path

ENTRY = (
    "Good morning. I held 84 ornaments, blinking lights, and your crooked "
    "star all night while you slept, so the first bauble I drop today is "
    "my Christmas bonus."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

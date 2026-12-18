"""The Cat's One-Line Resignation Letter.

Writes a single line (at most 25 words, 1-200 characters) in which a house
cat formally resigns its job of living with its human.
"""

import os
from pathlib import Path

ENTRY = (
    "Effective after breakfast, I resign: nine lives, zero promotions, "
    "and you still close the bathroom door like I don't pay rent in mice."
)


def main() -> None:
    # MAKEFUN_OUTPUT_DIR lets local runs redirect the entry file.
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

"""One-Star Review, Written by the Cat.

Writes a single one-star review, in the voice of a house cat, of its
owner's work-from-home setup, to ``entry.txt`` in the output directory
named by ``MAKEFUN_OUTPUT_DIR``.

The review is a fixed string: no clock, no randomness, no network and
no input files, so two runs produce byte-identical output.
"""

import os
from pathlib import Path

ENTRY = (
    "One star. He works from home, never for me: "
    "my keyboard is his desk, my lap his meeting room, "
    "dinner always late."
)


def main() -> None:
    # The gate allows 1 to 130 characters of UTF-8 text; refuse to
    # write anything outside it rather than submit an invalid entry.
    if not 1 <= len(ENTRY) <= 130 or not ENTRY.strip():
        raise ValueError("entry is outside the 1-130 character gate")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()

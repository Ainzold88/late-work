#!/usr/bin/env python3
"""One Line: The Funniest Excuse for Being Late to Work.

Writes the excuse — one line, 109 characters, inside the 160-character
limit — to /output/entry.txt, byte-exact with no trailing newline.

The gag: a key snapping in the lock turns "locked out" inside out —
he was locked out of leaving his own house, so the excuse is literally
true yet sounds impossible. Deadpan, specific, human; the final clause
carries the punchline.
"""

import os
from pathlib import Path

ENTRY = "Sorry I'm late. My key broke in the lock, which means I was technically locked out \u2014 of leaving my own house."


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()

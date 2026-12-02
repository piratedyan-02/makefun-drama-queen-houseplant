#!/usr/bin/env python3
"""Write one line of text to /output/entry.txt.

Entry for the make.fun bounty "Drama Queen Houseplant"
($2, https://make.fun/bounty/u-adzinsyariif-drama-queen-houseplant-8e43dba3),
by @piratedyan-02.

The line is fixed and deterministic: the program writes the same bytes
on every run. The plant speaks for itself: eleven days of thirst, then the insult of a replacement. Drama first, then the joke, then the voice.
"""

import os
from pathlib import Path

LINE = (
    "Eleven days without water and you're buying a SECOND plant to neglect — I can hear it wilting already."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()

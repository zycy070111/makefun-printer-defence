#!/usr/bin/env python3
"""The Printer's Defence: one line, the printer's own excuse."""

import os
from pathlib import Path

# Revised: swap the flat apology for a denial with a twist -- the printer
# claims it fainted, blaming months of neglect followed by a sudden
# 200-pages-in-five-minutes demand, so the punchline lands last.
LINE = (
    "I didn't jam, I fainted: you ignore me for months, "
    "then suddenly need 200 pages in five minutes."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert LINE.strip() == LINE and "\n" not in LINE
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()

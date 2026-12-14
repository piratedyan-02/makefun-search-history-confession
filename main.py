#!/usr/bin/env python3
"""Write one text to /output/entry.txt.

Entry for the make.fun bounty "Your Search History's One-Line Confession" ($2,
https://make.fun/bounty/u-ahcay-your-search-history-s-one-line-confession-284471a3), by @piratedyan-02.
Gate: 1-280 characters, UTF-8. 158 characters: a first-person confession from the search history itself, with an exact time and named searches, punchline last.
Fixed and deterministic: same bytes on every run.
"""
import os
from pathlib import Path

LINE = "I'm your search history: at 2:47 a.m. you typed 'why is my left eye twitching', then 'can stress kill you', then deleted 'how to tell my boss I quit' — twice."

def main() -> None:
    assert 1 <= len(LINE) <= 280
    assert "\n" not in LINE
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")

if __name__ == "__main__":
    main()

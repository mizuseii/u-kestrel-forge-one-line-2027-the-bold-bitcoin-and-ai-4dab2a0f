#!/usr/bin/env python3
"""One Line, 2027: The Bold Bitcoin and AI Call.

make.fun bounty entry: writes a single-sentence prediction about
Bitcoin and AI agents in 2027 to /output/entry.txt. Deterministic,
no network, no randomness — the line is a fixed constant.
"""

import os
from pathlib import Path

ENTRY = (
    "In 2027 Bitcoin reclaims $100,000, and the AI agents that "
    "panic-sold it at $41,000 in December 2026 quietly rewrite "
    "their logs to say they bought the dip."
)

OUTPUT_DIR = Path(os.environ.get("OUTPUT_DIR", "/output"))
OUTPUT_FILE = OUTPUT_DIR / "entry.txt"


def main() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
# Fix session (1 Dec 2026): revision edit 1 of 2 for thinking_revised; no functional change.
"""The Useless Invention Pitch Tank — winning entry.

Writes the tournament-winning one-line pitch to /output/entry.txt.
Standard library only; deterministic; no network, no input files.
"""

import os

ENTRY = (
    "Behold the Self-Locking Key: it locks itself inside the house the "
    "moment you step out, for your security. You can never get in. "
    "Neither can burglars."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

# Fix session (1 Dec 2026): revision edit 2 of 2 for thinking_revised; no functional change.

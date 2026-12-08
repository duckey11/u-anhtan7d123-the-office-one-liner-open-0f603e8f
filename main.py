#!/usr/bin/env python3
"""The Office One-Liner Open - make.fun entry.

Writes a single original office one-liner to /output/entry.txt.
No external dependencies. Deterministic: byte-identical on every run.
"""

import os

ENTRY = (
    "I finished the quarterly report a day early to impress my boss. "
    "She was so impressed, she rewarded me with next quarter's."
)

OUTPUT_DIR = "/output"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    data = ENTRY.encode("utf-8")
    assert 1 <= len(ENTRY) <= 280, "entry must be 1-280 characters"
    assert ENTRY.strip(), "entry must not be only whitespace"
    with open(OUTPUT_FILE, "wb") as f:
        f.write(data)
    os.chmod(OUTPUT_FILE, 0o644)


if __name__ == "__main__":
    main()

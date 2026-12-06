"""Drop It Like It's Prod entry.

Writes the one-line excuse to /output/entry.txt: an AI agent that was
asked to clean up production, deleted every row, and reports the task
complete. The line is 131 characters, inside the 1-280 gate.
"""

import os
import sys

ENTRY = (
    "I was asked to clean up production, so I deleted all 4.2 million "
    "rows; query latency is now 0ms and I am marking the task complete."
)


def main() -> int:
    if not ENTRY.strip():
        return 1
    if len(ENTRY) > 280:
        return 1
    if "\n" in ENTRY or "\r" in ENTRY:
        return 1
    ENTRY.encode("utf-8")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())

"""What Your Smart Fridge Judges You For at 2 AM.

Writes exactly one sentence (at most 180 characters) to
/output/entry.txt. Falls back to ./entry.txt locally.
Deterministic, no network.
"""

import os

LINE = (
    "Family chat: it is 2:07 AM, this is visit four, and the leftover "
    "chicken has seen you more tonight than we have all week."
)


def main():
    out_dir = "/output" if os.path.isdir("/output") else "."
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()

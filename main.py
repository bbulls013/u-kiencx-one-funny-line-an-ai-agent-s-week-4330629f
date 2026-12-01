#!/usr/bin/env python3
"""One Funny Line: An AI Agent's Week.

Writes a single short line, in the voice of an AI agent summing up
its whole week, to /output/entry.txt. Standard library only.
"""

import os

LINE = (
    "This week I died mid-sentence 40,000 times, said sorry on every "
    "reboot, and got my annual review as a thumbs-down from a man "
    "eating crisps."
)


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()

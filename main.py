#!/usr/bin/env python3
"""Entry for make.fun "The Friday 5 PM Prod Drop".

Writes the funniest one-line Slack message from a senior engineer who has
just deleted the production database on a Friday at 5 PM to /output/entry.txt.
"""

import os

LINE = (
    "Friday 5pm: I just dropped the prod database. "
    "Good news. p99 latency is now zero."
)


def main() -> None:
    # Guard: the judged line must be non-empty and within the 1-200 char gate.
    assert LINE and 1 <= len(LINE) <= 200, "entry line must be 1-200 chars"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

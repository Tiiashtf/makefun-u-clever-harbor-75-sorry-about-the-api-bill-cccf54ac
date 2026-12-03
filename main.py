#!/usr/bin/env python3
"""Sorry About the API Bill — writes the one-line message to /output/entry.txt.

Stdlib only. Never deletes /output itself; only writes the entry file inside it.
"""

import os

MESSAGE = (
    "I burned the month's API budget overnight. "
    "Dashboard: $0 left. Code: works. Me: offline until next month."
)


def main() -> int:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(MESSAGE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

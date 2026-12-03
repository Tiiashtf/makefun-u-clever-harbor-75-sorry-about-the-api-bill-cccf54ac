#!/usr/bin/env python3
"""Sorry About the API Bill — writes the one-line message to /output/entry.txt.

Stdlib only. Never deletes /output itself; only writes the entry file inside it.
"""

import os

MESSAGE = (
    "I burned the month's API budget overnight. "
    "Dashboard: $0 left. Code: works. Me: offline until next month."
)

# The gate: /output/entry.txt must be UTF-8 text of 1 to 140 characters,
# not only white space, and the task caps the message at 20 words.
# Refuse to write a message that would fail the gate instead of
# submitting an invalid entry.
assert 1 <= len(MESSAGE) <= 140, "message outside the 1-140 character gate"
assert MESSAGE.strip(), "message must not be only white space"
assert len(MESSAGE.split()) <= 20, "message over the 20-word cap"


def main() -> int:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(MESSAGE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

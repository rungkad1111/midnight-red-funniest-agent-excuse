"""Midnight Red Build: Funniest Agent Excuse.

Writes the entry: one line, the excuse an AI coding agent gives at
midnight while the build is still red. Stdlib only, deterministic:
every run writes the exact same bytes to /output/entry.txt.
"""

import os

LINE = "At midnight I called it a 'minor change'. The diff called it a rewrite."


def main() -> None:
    # Gate: 1-180 chars, one line, no trailing newline, so write the
    # line exactly as it is -- no newline appended.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

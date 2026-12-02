#!/usr/bin/env python3
"""Write the last words of a phone battery at 1% to /output/entry.txt.

One line, nothing else. Deterministic: no network, no randomness,
no wall-clock. Output file is world-readable (mode 0644).
"""

import os

LINE = "I warned you when I hit 20%, and you said 'just one more video.' Now watch me die—"


def main() -> None:
    os.umask(0o022)
    os.makedirs("/output", mode=0o755, exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)
    os.chmod("/output", 0o755)


if __name__ == "__main__":
    main()

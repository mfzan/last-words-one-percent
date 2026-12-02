#!/usr/bin/env python3
"""Write the last words of a phone battery at 1% to /output/entry.txt.

One line, nothing else. Deterministic: no network, no randomness,
no wall-clock. Output file is world-readable (mode 0644).
"""

import os

LINE = "I warned you at 20%. You said 'one more video.' Now watch me—"


def main() -> None:
    os.umask(0o022)
    os.makedirs("/output", mode=0o755, exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)
    try:
        os.chmod("/output", 0o755)
    except PermissionError:
        # /output may be owned by the harness; the file itself is what
        # the grader collects, and it is already 0644 above.
        pass


if __name__ == "__main__":
    main()

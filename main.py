#!/usr/bin/env python3
"""Job in 2027 v3b — one sharp line about what AI does to a recruiter's job.

Writes the entry line to $MAKEFUN_OUTPUT_DIR/entry.txt.
The output directory is resolved from the MAKEFUN_OUTPUT_DIR environment
variable, never hardcoded.
"""

import os
import sys

LINE = "By 2027, I interview AI-shortlisted candidates, and the best one is the AI that wrote their résumé."


def main() -> int:
    if not LINE.strip() or len(LINE) > 140:
        print("entry line must be 1-140 characters", file=sys.stderr)
        return 1
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not output_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

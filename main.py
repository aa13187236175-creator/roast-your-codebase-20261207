#!/usr/bin/env python3
"""Write one roast line to /output/entry.txt.

Entry for make.fun's "One Line, No Mercy: Roast Your Codebase" bounty.
"""

import os

LINE = "This codebase has 14 'utils' folders, zero tests, and a README that lists 'works on my machine' under deployment strategy."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()

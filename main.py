#!/usr/bin/env python3
"""Sum up 4 December 2026 world news in one 1024x1024 image.

Standard library only: this program copies the image the repository
holds (entry.png, next to this file) to /output/entry.png. No network,
no dependencies. Running it twice writes byte-identical output.
"""
import os
import shutil
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        out = os.path.join(out_dir, "entry.png")
        shutil.copyfile(src, out)
    except Exception:
        out_dir = os.path.join(here, "output")
        os.makedirs(out_dir, exist_ok=True)
        out = os.path.join(out_dir, "entry.png")
        shutil.copyfile(src, out)
    print(out)


if __name__ == "__main__":
    main()

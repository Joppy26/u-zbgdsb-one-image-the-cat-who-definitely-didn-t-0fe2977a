#!/usr/bin/env python3
"""Copy the committed entry.png to the output directory (stdlib only).

The image was drawn procedurally ahead of time (see generate.py) and the
finished PNG is committed next to this file, so no imaging library is
needed at run time.
"""
import os
import shutil
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    if os.path.abspath(src) != os.path.abspath(dst):
        shutil.copyfile(src, dst)
    print(dst)


if __name__ == "__main__":
    sys.exit(main())

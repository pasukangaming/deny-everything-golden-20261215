#!/usr/bin/env python3
"""Deny Everything entry: copy the pre-drawn cartoon to /output/entry.png."""
import os
import shutil

SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
DST = "/output/entry.png"


def main():
    if not os.path.isfile(SRC):
        raise SystemExit(f"missing pre-drawn entry image: {SRC}")
    os.makedirs(os.path.dirname(DST), exist_ok=True)
    shutil.copyfile(SRC, DST)
    print(f"wrote {DST} ({os.path.getsize(DST)} bytes)")


if __name__ == "__main__":
    main()

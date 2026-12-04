#!/usr/bin/env python3
"""Copy entry.png to /output/entry.png.

Deterministic, no network, no arguments. The entry image is rendered
offline and stored in this repo as entry.png; this program only places
it where the grader expects it.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
DST = "/output/entry.png"


def main():
    os.makedirs(os.path.dirname(DST), exist_ok=True)
    shutil.copyfile(SRC, DST)
    print("wrote", DST, os.path.getsize(DST), "bytes")


if __name__ == "__main__":
    main()

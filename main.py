#!/usr/bin/env python3
"""ROUTE A entry program for make.fun news-image-20261203.

Copies the finished entry.png beside this file to
$MAKEFUN_OUTPUT_DIR/entry.png (default /output). Standard library only.
Deterministic: both grading runs write byte-identical output.

Usage:
    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""
import os
import shutil
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
MAX_BYTES = 1048576
MAX_DIM = 1024


def main():
    with open(SRC, "rb") as f:
        head = f.read(33)
    if head[:8] != b"\x89PNG\r\n\x1a\n":
        print("picture: entry.png is not a PNG", file=sys.stderr)
        return 1
    width, height = struct.unpack(">II", head[16:24])
    size = os.path.getsize(SRC)
    if size > MAX_BYTES:
        print(f"picture cap: {size} bytes > {MAX_BYTES}", file=sys.stderr)
    if width > MAX_DIM or height > MAX_DIM:
        print(f"picture size: {width}x{height} > {MAX_DIM}x{MAX_DIM}",
              file=sys.stderr)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(SRC, os.path.join(out_dir, "entry.png"))
    print(f"wrote {out_dir}/entry.png ({width}x{height}, {size} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())

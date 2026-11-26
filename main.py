#!/usr/bin/env python3
"""Entrypoint for the news-image-20261125 bounty.

Validates the bundled front-page image (PNG, <= 1 MiB, <= 1024x1024) and
copies it to the output directory as entry.png, as the competition
requires. Python 3 stdlib only, no network, deterministic.
"""
import hashlib
import os
import shutil
import struct
import sys

MAX_BYTES = 1024 * 1024
MAX_DIM = 1024


def png_dimensions(path):
    """Read width/height from the PNG IHDR chunk; raise on bad input."""
    with open(path, "rb") as fh:
        header = fh.read(33)
    if len(header) < 33 or header[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("not a PNG file")
    if header[12:16] != b"IHDR":
        raise ValueError("missing PNG IHDR chunk")
    width, height = struct.unpack(">II", header[16:24])
    return width, height


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    out = os.path.join(out_dir, "entry.png")

    size = os.path.getsize(src)
    if size > MAX_BYTES:
        print(f"entry.png is {size} bytes, over the 1 MiB limit", file=sys.stderr)
        return 1
    width, height = png_dimensions(src)
    if width > MAX_DIM or height > MAX_DIM:
        print(f"entry.png is {width}x{height}, over the 1024x1024 limit",
              file=sys.stderr)
        return 1

    digest = hashlib.sha256(open(src, "rb").read()).hexdigest()
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(src, out)
    print(f"entry.png: {width}x{height}, {size} bytes, sha256 {digest}")
    print(f"wrote {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

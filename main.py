#!/usr/bin/env python3
"""Cutest Kitten Picture Showdown — entry program (v2).

Copies the pre-rendered kitten picture shipped in this repository
(entry.png, next to this file) to /output/entry.png, then verifies the
copy: valid PNG signature, dimensions within 1024x1024, file size
within 1 MiB, and byte-identical to the shipped source.

Stdlib only: the grading sandbox has no network and no third-party
packages, so this program must not import anything beyond the standard
library. It never deletes /output itself — it only clears stale files
inside it.
"""
import hashlib
import os
import shutil
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
DST_DIR = "/output"
DST = os.path.join(DST_DIR, "entry.png")
MAX_BYTES = 1_048_576
MAX_DIM = 1024
PNG_SIG = b"\x89PNG\r\n\x1a\n"


def png_dimensions(path):
    """Return (width, height) of a PNG by reading its IHDR chunk."""
    with open(path, "rb") as f:
        header = f.read(33)
    if len(header) < 33 or header[:8] != PNG_SIG or header[12:16] != b"IHDR":
        raise ValueError("not a PNG file")
    width, height = struct.unpack(">II", header[16:24])
    return width, height


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def main() -> int:
    if not os.path.isfile(SRC):
        print("entry.png not found next to main.py", file=sys.stderr)
        return 1
    try:
        width, height = png_dimensions(SRC)
    except ValueError as exc:
        print(f"shipped entry.png is invalid: {exc}", file=sys.stderr)
        return 1
    if width > MAX_DIM or height > MAX_DIM:
        print(f"shipped entry.png too large: {width}x{height}", file=sys.stderr)
        return 1
    if os.path.getsize(SRC) > MAX_BYTES:
        print("shipped entry.png exceeds 1 MiB", file=sys.stderr)
        return 1

    os.makedirs(DST_DIR, exist_ok=True)
    for name in os.listdir(DST_DIR):
        path = os.path.join(DST_DIR, name)
        if os.path.isfile(path) and path != DST:
            os.remove(path)
    shutil.copyfile(SRC, DST)

    # Verify the copy before reporting success.
    if sha256(SRC) != sha256(DST):
        print("copy mismatch: /output/entry.png differs from entry.png",
              file=sys.stderr)
        return 1
    width, height = png_dimensions(DST)
    size = os.path.getsize(DST)
    print(f"wrote {DST} ({width}x{height}, {size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

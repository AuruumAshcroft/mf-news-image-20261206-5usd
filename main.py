#!/usr/bin/env python3
"""Today's News in One Image - Sunday 6 December 2026.

Stdlib-only entry program. The front page was pre-rendered and ships in
this repo as entry.png (1024x1024 PNG; six stories, all first reported
on 6 December 2026, sources named on the page). This program only
validates the shipped PNG and copies it to the output directory.
No network, no fonts, deterministic.
"""

import os
import shutil
import struct
import sys

MAX_BYTES = 1_048_576
EXPECTED_W, EXPECTED_H = 1024, 1024
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def read_png_size(path):
    """Return (width, height) from the PNG IHDR chunk; raise if not a PNG."""
    with open(path, "rb") as f:
        header = f.read(33)
    if len(header) < 33 or header[:8] != PNG_SIGNATURE:
        raise ValueError("not a PNG file: %s" % path)
    if struct.unpack(">I", header[8:12])[0] != 13:
        raise ValueError("PNG IHDR chunk has wrong length: %s" % path)
    if header[12:16] != b"IHDR":
        raise ValueError("PNG missing IHDR chunk: %s" % path)
    width, height = struct.unpack(">II", header[16:24])
    return width, height


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    if not os.path.isfile(src):
        print("missing entry.png next to main.py", file=sys.stderr)
        return 1
    size = os.path.getsize(src)
    if size > MAX_BYTES:
        print("entry.png too large: %d bytes" % size, file=sys.stderr)
        return 1
    try:
        width, height = read_png_size(src)
    except ValueError as exc:
        print(str(exc), file=sys.stderr)
        return 1
    if (width, height) != (EXPECTED_W, EXPECTED_H):
        print("entry.png wrong size: %dx%d" % (width, height), file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        out_dir = "/output" if os.path.isdir("/output") else "."
    os.makedirs(out_dir, exist_ok=True)
    out = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, out)
    os.chmod(out, 0o644)
    print("wrote %s (%d, %d) %d bytes" % (out, width, height,
                                          os.path.getsize(out)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())


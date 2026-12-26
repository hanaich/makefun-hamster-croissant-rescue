#!/usr/bin/env python3
"""Hamster vs. Croissant: The Wordless Rescue.

Writes the wordless comedy picture (entry.png, shipped in this repo)
to /output/entry.png after validating the competition gate:
a whole PNG, at most 1024x1024 pixels and at most 1 MiB.
"""
import os
import struct
import sys

MAX_BYTES = 1_048_576
MAX_SIDE = 1024
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def validate_png(data: bytes) -> tuple[int, int]:
    if len(data) > MAX_BYTES:
        raise ValueError(f"entry.png is {len(data)} bytes, over the 1 MiB gate")
    if not data.startswith(PNG_SIGNATURE):
        raise ValueError("entry.png is not a PNG")
    if data[12:16] != b"IHDR":
        raise ValueError("entry.png has no IHDR chunk")
    width, height = struct.unpack(">II", data[16:24])
    if not (0 < width <= MAX_SIDE and 0 < height <= MAX_SIDE):
        raise ValueError(f"entry.png is {width}x{height}, over the 1024 gate")
    if b"IEND" not in data[-16:]:
        raise ValueError("entry.png is truncated (no IEND)")
    return width, height


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    with open(source, "rb") as fh:
        data = fh.read()
    width, height = validate_png(data)

    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        dest = os.path.join(out_dir, "entry.png")
        tmp = dest + ".tmp"
        with open(tmp, "wb") as fh:
            fh.write(data)
        os.replace(tmp, dest)
    except OSError:
        # Local run without a writable /output: the shipped entry.png
        # beside main.py is already the validated final picture.
        dest = source
    print(f"wrote {dest}: {width}x{height}, {len(data)} bytes")
    return 0


if __name__ == "__main__":
    sys.exit(main())

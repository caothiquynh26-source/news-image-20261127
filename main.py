#!/usr/bin/env python3
"""make.fun entry: sum up 27 November's world news in one image.

Copies the pre-rendered entry.png (1024x1024, under 1 MiB) that sits next
to this file into the output directory. Standard library only, no network,
no randomness: two runs write identical bytes.

The image itself is drawn by build_image.py during the build; this program
only delivers it, exactly as the kit's starter does.
"""
import hashlib
import os
import shutil
import struct
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.png"
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
LIMIT = 1_048_576
MAX_SIDE = 1024


def output_path() -> Path:
    root = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return Path(root) / "entry.png"


def main() -> None:
    data = SOURCE.read_bytes()
    if data[:8] != PNG_MAGIC:
        raise SystemExit("entry.png is not a PNG file")
    if len(data) > LIMIT:
        raise SystemExit("entry.png is over the 1 MiB limit")
    width, height = struct.unpack(">II", data[16:24])
    if width > MAX_SIDE or height > MAX_SIDE:
        raise SystemExit("entry.png is larger than 1024x1024")
    dest = output_path()
    dest.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SOURCE, dest)
    written = dest.read_bytes()
    if hashlib.sha256(written).hexdigest() != hashlib.sha256(data).hexdigest():
        raise SystemExit("output does not match entry.png")
    print("wrote %s (%d bytes, sha256 %s)"
          % (dest, len(written), hashlib.sha256(written).hexdigest()))


if __name__ == "__main__":
    main()

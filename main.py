#!/usr/bin/env python3
"""Sum up 6 December 2026 world news in one image.

Standard library only: this program copies the finished image
``entry.png`` from the repository root to the grader's output
directory. It draws nothing and needs no third-party package,
no network and no randomness.

The image itself (1024x1024 PNG, 111,885 bytes) was drawn before
the competition opened, from six verified 6 December 2026
headlines; only this entry-point program was rewritten after
the competition opened, to the official starter's copy pattern.

Run: python3 main.py
Writes: /output/entry.png (or $MAKEFUN_OUTPUT_DIR/entry.png)
"""

import hashlib
import os
import shutil
import struct
import sys
from pathlib import Path

SOURCE_NAME = "entry.png"
EXPECTED_SHA256 = "e40cf54b599995d94d1a9a6b6be2e6859a174485def496cae98a858ed1b0b793"
EXPECTED_SIZE = 111885
MAX_BYTES = 1_048_576
MAX_WIDTH = 1024
MAX_HEIGHT = 1024


def png_size(data: bytes) -> tuple[int, int] | None:
    """Width/height from a PNG IHDR header, stdlib only."""
    if len(data) < 24:
        return None
    if data[:8] != b"\x89PNG\r\n\x1a\n" or data[12:16] != b"IHDR":
        return None
    width, height = struct.unpack(">II", data[16:24])
    return width, height


def main() -> int:
    here = Path(__file__).resolve().parent
    source = here / SOURCE_NAME
    if not source.is_file():
        print(f"error: {SOURCE_NAME} not found beside main.py", file=sys.stderr)
        return 1

    data = source.read_bytes()
    if len(data) != EXPECTED_SIZE:
        print(
            f"error: {SOURCE_NAME} is {len(data)} bytes, expected {EXPECTED_SIZE}",
            file=sys.stderr,
        )
        return 1
    if hashlib.sha256(data).hexdigest() != EXPECTED_SHA256:
        print(f"error: {SOURCE_NAME} SHA-256 does not match the verified image",
              file=sys.stderr)
        return 1
    size = png_size(data)
    if size is None:
        print(f"error: {SOURCE_NAME} is not a PNG", file=sys.stderr)
        return 1
    if size[0] > MAX_WIDTH or size[1] > MAX_HEIGHT:
        print(
            f"error: {SOURCE_NAME} is {size[0]}x{size[1]}, over the "
            f"{MAX_WIDTH}x{MAX_HEIGHT} limit",
            file=sys.stderr,
        )
        return 1
    if len(data) > MAX_BYTES:
        print(
            f"error: {SOURCE_NAME} is {len(data)} bytes, over the 1 MiB limit",
            file=sys.stderr,
        )
        return 1

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    dest = out_dir / SOURCE_NAME
    shutil.copyfile(source, dest)
    # Read the copy back and check it is the verified image, byte for byte.
    copied = dest.read_bytes()
    if hashlib.sha256(copied).hexdigest() != EXPECTED_SHA256:
        print(f"error: copied {SOURCE_NAME} does not match the verified image",
              file=sys.stderr)
        return 1
    print(str(dest))
    print(f"copied {SOURCE_NAME} ({len(data)} bytes, {size[0]}x{size[1]})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

"""Entrypoint: write the fridge-at-3-a.m. image to the output folder.

The picture itself (entry.png, drawn by render_fridge.py) ships in the
repository. This program checks it against the competition gate --
a whole PNG, exactly 1024x1024, at most 1 MiB, every chunk CRC intact,
nothing after IEND -- then copies it byte-identically to
$MAKEFUN_OUTPUT_DIR/entry.png (or /output/entry.png).

Standard library only, no network, no randomness, no timestamps, so
both grading runs write identical bytes.
"""

import hashlib
import os
import struct
import sys
import zlib
from pathlib import Path

SIGNATURE = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1_048_576
SIZE = 1024


def check_png(data):
    """Return (width, height) or raise ValueError describing the flaw."""
    if len(data) > MAX_BYTES:
        raise ValueError("over the 1 MiB cap: %d bytes" % len(data))
    if data[:8] != SIGNATURE:
        raise ValueError("bad PNG signature")
    pos = 8
    dims = None
    while pos < len(data):
        if pos + 8 > len(data):
            raise ValueError("truncated chunk header at %d" % pos)
        length = struct.unpack(">I", data[pos:pos + 4])[0]
        kind = data[pos + 4:pos + 8]
        body = data[pos + 8:pos + 8 + length]
        if len(body) != length or pos + 12 + length > len(data):
            raise ValueError("chunk %r overruns the file" % kind)
        crc = struct.unpack(">I", data[pos + 8 + length:pos + 12 + length])[0]
        if zlib.crc32(kind + body) & 0xFFFFFFFF != crc:
            raise ValueError("bad CRC in chunk %r" % kind)
        if dims is None and kind != b"IHDR":
            raise ValueError("first chunk is not IHDR")
        if kind == b"IHDR":
            dims = struct.unpack(">II", body[:8])
        pos += 12 + length
        if kind == b"IEND":
            break
    else:
        raise ValueError("missing IEND chunk")
    if pos != len(data):
        raise ValueError("trailing bytes after IEND")
    if dims != (SIZE, SIZE):
        raise ValueError("dimensions %r, want %dx%d" % (dims, SIZE, SIZE))
    return dims


def main():
    here = Path(__file__).resolve().parent
    try:
        data = (here / "entry.png").read_bytes()
    except FileNotFoundError:
        print("entry.png missing next to main.py", file=sys.stderr)
        return 1
    try:
        width, height = check_png(data)
    except ValueError as exc:
        print("entry.png fails the gate: %s" % exc, file=sys.stderr)
        return 1
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.png"
    target.write_bytes(data)
    if target.read_bytes() != data:
        print("written copy differs from entry.png", file=sys.stderr)
        return 1
    print("entry.png %dx%d, %d bytes, sha256 %s"
          % (width, height, len(data), hashlib.sha256(data).hexdigest()))
    print("wrote", target)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

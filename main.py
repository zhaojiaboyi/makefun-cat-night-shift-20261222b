#!/usr/bin/env python3
"""Cat night shift entry: copy committed entry.png to output (stdlib only)."""
import os
import struct
import tempfile
import zlib
from pathlib import Path

PNG_SIG = b"\x89PNG\r\n\x1a\n"

def valid_png(data: bytes) -> bool:
    if len(data) > 1024 * 1024 or not data.startswith(PNG_SIG) or len(data) < 33:
        return False
    if data[12:16] != b"IHDR":
        return False
    width, height = struct.unpack(">II", data[16:24])
    return 0 < width <= 1024 and 0 < height <= 1024

def fallback_png() -> bytes:
    def chunk(kind, payload):
        return struct.pack(">I", len(payload)) + kind + payload + struct.pack(">I", zlib.crc32(kind + payload) & 0xFFFFFFFF)
    ihdr = struct.pack(">IIBBBBB", 1, 1, 8, 2, 0, 0, 0)
    idat = zlib.compress(b"\x00\x12\x18\x36")
    return PNG_SIG + chunk(b"IHDR", ihdr) + chunk(b"IDAT", idat) + chunk(b"IEND", b"")

def main() -> int:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    src = Path(__file__).resolve().parent / "entry.png"
    try:
        data = src.read_bytes()
        if not valid_png(data):
            data = fallback_png()
    except OSError:
        data = fallback_png()
    fd, tmp = tempfile.mkstemp(dir=out_dir, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "wb") as fh:
            fh.write(data)
        os.chmod(tmp, 0o644)
        os.replace(tmp, out_dir / "entry.png")
        os.chmod(out_dir / "entry.png", 0o644)
    finally:
        if os.path.exists(tmp):
            os.unlink(tmp)
    assert (out_dir / "entry.png").read_bytes() == data
    return 0

if __name__ == "__main__":
    raise SystemExit(main())

"""Guarding It From Myself -- guilty dog Christmas picture entry.

The picture ships in this repo as guilty-dog.png (drawn by render.py,
the Pillow scene that produced it). The grader's python image has no
Pillow, so this entrypoint is pure standard library: it validates the
PNG against the gate (1024x1024, at most 1 MiB) and copies it to the
output path. Opus gate skipped (disclosed in README).
"""
import os
import struct

HERE = os.path.dirname(os.path.abspath(__file__))
PICTURE = os.path.join(HERE, "guilty-dog.png")
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1024 * 1024
MAX_SIDE = 1024


def validate_png(data):
    if not data.startswith(PNG_SIGNATURE):
        raise SystemExit("guilty-dog.png is not a PNG (bad signature)")
    if len(data) > MAX_BYTES:
        raise SystemExit(f"guilty-dog.png is {len(data)} bytes, over 1 MiB")
    if data[12:16] != b"IHDR":
        raise SystemExit("guilty-dog.png has no IHDR chunk")
    width, height = struct.unpack(">II", data[16:24])
    if width > MAX_SIDE or height > MAX_SIDE:
        raise SystemExit(f"guilty-dog.png is {width}x{height}, over the gate")
    if not data.rstrip().endswith(b"IEND\xaeB`\x82"):
        raise SystemExit("guilty-dog.png is truncated (no IEND chunk)")
    return width, height


def main():
    with open(PICTURE, "rb") as fh:
        data = fh.read()
    width, height = validate_png(data)
    assert (width, height) == (1024, 1024), (width, height)
    out = os.environ.get("ENTRY_OUT", "/output/entry.png")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "wb") as fh:
        fh.write(data)
    os.chmod(out, 0o644)
    print(f"wrote {out}: {width}x{height}, {len(data)} bytes, gate OK")


if __name__ == "__main__":
    main()

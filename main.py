"""Entry for make.fun news-image-20261205: "Sum up 5 December's world
news in one image".

The picture is `entry.png` beside this program: a newspaper front page
for Saturday 5 December 2026, drawn in this session (the six panel
pictures were generated here, the page was composed with Pillow by
draw.py at build time; this program itself needs only the standard
library). Each story on the page was checked against a report first
published on 5 December 2026, and stories that turned out to belong to
an earlier day (the Sarov blast, the Papua toll, a Bundestag vote from
5 December 2025) were left out.

Running the program copies the PNG, byte for byte, into the directory
named by MAKEFUN_OUTPUT_DIR (/output by default). Before copying it
checks the file really is a PNG inside the competition limits (at most
1 MiB, at most 1024x1024 pixels), and afterwards it prints the size and
sha256 of what it wrote so the grader's two runs can be compared.

Local run:
    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import hashlib
import os
import shutil
import struct
import sys

BYTE_LIMIT = 1_048_576
SIDE_LIMIT = 1024
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def png_dimensions(path):
    """(width, height) read from the IHDR chunk, or None if not a PNG."""
    with open(path, "rb") as fh:
        header = fh.read(33)
    if len(header) < 33 or not header.startswith(PNG_SIGNATURE):
        return None
    if header[12:16] != b"IHDR":
        return None
    return struct.unpack(">II", header[16:24])


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.png")

    dims = png_dimensions(source)
    if dims is None:
        print("main.py: entry.png is not a PNG file", file=sys.stderr)
        return 1
    width, height = dims
    nbytes = os.path.getsize(source)
    failures = []
    if nbytes > BYTE_LIMIT:
        failures.append(f"{nbytes} bytes is over the 1 MiB limit")
    if width > SIDE_LIMIT or height > SIDE_LIMIT:
        failures.append(f"{width}x{height} is over the 1024x1024 limit")
    if failures:
        print("main.py: entry.png fails the gate: " + "; ".join(failures),
              file=sys.stderr)
        return 1

    shutil.copyfile(source, target)
    if os.path.getsize(target) != nbytes:
        print("main.py: copied file size differs from the source",
              file=sys.stderr)
        return 1
    with open(target, "rb") as fh:
        digest = hashlib.sha256(fh.read()).hexdigest()
    print(f"main.py: wrote {target} "
          f"({nbytes} bytes, {width}x{height}, sha256 {digest})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

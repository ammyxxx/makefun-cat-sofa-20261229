#!/usr/bin/env python3
"""Entry for make.fun: One Image — The Cat Who Definitely Didn't Touch the Sofa.

Copies the bundled picture (entry.jpg, 1024x1024 JPEG) to the output path
the bounty gate reads: $OUTPUT_DIR/entry.png (default /output/entry.png).
The gate accepts a whole PNG or JPEG at that path, at most 1 MiB.
"""

import os
import shutil
import sys


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.jpg")
    if not os.path.isfile(src):
        print(f"missing bundled image: {src}", file=sys.stderr)
        return 1
    size = os.path.getsize(src)
    if size > 1024 * 1024:
        print(f"bundled image is {size} bytes, over the 1 MiB gate", file=sys.stderr)
        return 1
    with open(src, "rb") as fh:
        magic = fh.read(3)
    if magic != b"\xff\xd8\xff":
        print("bundled image is not a JPEG", file=sys.stderr)
        return 1
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    print(f"wrote {dst} ({os.path.getsize(dst)} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""news-image-20261128 variant B — Atlas of a Day.

Copies the pre-rendered entry.png into the output directory.
Standard library only: no image libraries, no network.
The output directory is created if needed and never removed, so a
grader-mounted /output stays intact. Runs are byte-identical: the
same source bytes are copied verbatim on every run.
"""
import hashlib
import os
import shutil
import sys

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    with open(src, "rb") as f:
        data = f.read()
    if not data.startswith(PNG_MAGIC):
        print("entry.png is not a PNG file", file=sys.stderr)
        return 1
    if len(data) > 1048576:
        print("entry.png exceeds 1 MiB", file=sys.stderr)
        return 1
    digest = hashlib.sha256(data).hexdigest()
    print("entry.png: %d bytes sha256=%s" % (len(data), digest))
    shutil.copyfile(src, dst)
    with open(dst, "rb") as f:
        written = f.read()
    if written != data:
        print("output bytes differ from entry.png", file=sys.stderr)
        return 1
    if hashlib.sha256(written).hexdigest() != digest:
        print("output sha256 mismatch", file=sys.stderr)
        return 1
    print("wrote %s (%d bytes)" % (dst, len(written)))
    return 0


if __name__ == "__main__":
    sys.exit(main())

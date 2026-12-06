#!/usr/bin/env python3
"""Copy entry.png to the output directory and verify the copy.

The entry image is the whole deliverable; this program places it where the
grader expects it and proves the copy is byte-identical to the source.
"""

import hashlib
import os
import shutil
import sys

EXPECTED_SIZE = 430452
EXPECTED_SHA256 = "dea5b9dfa26e33e7429b7dbae4e60ed2f33e92bf96f7068c770d7b517c88de2c"


def sha256_file(path: str) -> str:
    digest = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")

    shutil.copyfile(src, dst)

    size = os.path.getsize(dst)
    if size != EXPECTED_SIZE:
        print(f"error: {dst} is {size} bytes, expected {EXPECTED_SIZE}", file=sys.stderr)
        return 1

    if sha256_file(dst) != EXPECTED_SHA256:
        print(f"error: {dst} sha256 mismatch", file=sys.stderr)
        return 1

    print(f"ok: {dst} ({size} bytes, sha256 verified)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

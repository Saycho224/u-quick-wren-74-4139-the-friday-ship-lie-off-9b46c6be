#!/usr/bin/env python3
"""The Friday Ship Lie-Off entry program.

Writes one line of text -- the most convincing lie a developer tells
themselves right before shipping on a Friday -- to entry.txt in the
output directory, then verifies the written copy is byte-identical
to the shipped entry by comparing bytes and sha256.

Standard library only. No network access.
"""

import hashlib
import os
import sys

ENTRY = "Rollback is one click away and I've never needed it, so this Friday deploy is already tested."


def main() -> int:
    text = ENTRY
    if not (1 <= len(text) <= 140):
        print(f"entry is {len(text)} characters, must be 1-140", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry is only white space", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("entry must be a single line", file=sys.stderr)
        return 1

    data = text.encode("utf-8")
    expected_sha256 = hashlib.sha256(data).hexdigest()

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write(data)

    with open(path, "rb") as f:
        written = f.read()
    if written != data:
        print("written entry.txt is not byte-identical to the entry", file=sys.stderr)
        return 1
    written_sha256 = hashlib.sha256(written).hexdigest()
    if written_sha256 != expected_sha256:
        print("sha256 mismatch on written entry.txt", file=sys.stderr)
        return 1

    print(f"wrote {path} ({len(data)} bytes, sha256 {written_sha256})")
    print(f"entry ({len(text)} chars): {text}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

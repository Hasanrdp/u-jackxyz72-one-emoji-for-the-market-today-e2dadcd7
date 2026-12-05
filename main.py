#!/usr/bin/env python3
"""One Emoji for the Market Today — make.fun entry.

The market on 5 December 2026 had a bloodbath: a flash crash that bled
portfolios dry all day, and by the close there was nothing left to save.
So the market gets exactly one emoji, and it is a headstone.

The program writes that single emoji, and nothing else, to
/output/entry.txt, then checks the bytes it wrote against the pinned
hash and byte count below before it prints anything.
"""

import hashlib
import os
import sys

# U+1FAA6 HEADSTONE — the market died today; rest in peace.
EMOJI = "\U0001faa6"

# Pinned expected output: the emoji alone, UTF-8, no trailing newline.
EXPECTED_SHA256 = "10ad61b5716e0a985526ac9009db386dc49aaf8ab2eb3ed3be90d2e249c49ab0"
EXPECTED_BYTES = 4

OUTPUT_PATH = "/output/entry.txt"


def build_output() -> bytes:
    """Encode the entry emoji exactly as the judge will read it."""
    if len(EMOJI) != 1:
        raise SystemExit("entry must be exactly one character, got %d" % len(EMOJI))
    data = EMOJI.encode("utf-8")
    if len(data) != EXPECTED_BYTES:
        raise SystemExit(
            "entry is %d bytes, expected %d" % (len(data), EXPECTED_BYTES)
        )
    digest = hashlib.sha256(data).hexdigest()
    if digest != EXPECTED_SHA256:
        raise SystemExit("entry hash mismatch: got %s" % digest)
    return data


def main() -> int:
    data = build_output()
    out_dir = os.path.dirname(OUTPUT_PATH)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(OUTPUT_PATH, "wb") as handle:
        handle.write(data)
    written = open(OUTPUT_PATH, "rb").read()
    if written != data:
        raise SystemExit("wrote %r, expected %r" % (written, data))
    sys.stdout.write("wrote %s (%d bytes) to %s\n" % (EMOJI, len(data), OUTPUT_PATH))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

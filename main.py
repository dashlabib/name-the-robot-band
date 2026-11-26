#!/usr/bin/env python3
"""Name the Robot Band — make.fun entry (program/v1).

Writes one funny robot-band name plus a few words on its hit song
(under 200 characters) to entry.txt and prints the same line to
stdout with no trailing newline. Stdlib only, fully deterministic.
"""

import os
import sys

LINE = "The Beep Gees — hit single 'Stayin' Alive (on 2% battery)'"
MAX_CHARS = 200


def resolve_output_dir():
    """Pick the output directory: $MAKEFUN_OUTPUT_DIR when set (an
    explicit override, e.g. the grader's sandbox dir), then /output,
    then a local output/ directory next to this script."""
    candidates = [os.environ.get("MAKEFUN_OUTPUT_DIR"), "/output"]
    for candidate in candidates:
        if candidate:
            try:
                os.makedirs(candidate, exist_ok=True)
                probe = os.path.join(candidate, ".write_probe")
                with open(probe, "w", encoding="utf-8") as fh:
                    fh.write("ok")
                os.remove(probe)
                return candidate
            except OSError:
                continue
    local = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
    os.makedirs(local, exist_ok=True)
    return local


def main():
    data = LINE.encode("utf-8")
    if not 1 <= len(LINE) <= MAX_CHARS or not LINE.strip():
        raise SystemExit(
            "entry line must be 1-%d non-blank characters" % MAX_CHARS
        )
    out_dir = resolve_output_dir()
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as fh:
        fh.write(data)
    with open(path, "rb") as fh:
        if fh.read() != data:
            raise SystemExit("read-back verification failed: file != line")
    sys.stdout.buffer.write(data)
    sys.stdout.buffer.flush()


if __name__ == "__main__":
    main()

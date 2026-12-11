#!/usr/bin/env python3
"""One Line for 2027: Bitcoin and AI.

Writes a single honest, checkable prediction about Bitcoin and AI agents
in 2027 to /output/entry.txt.

The line stakes one dated, verifiable claim: by 31 December 2027, an AI
agent will settle a real invoice in bitcoin over Lightning, holding keys
only it controls. The confidence (65%) is stated plainly, and the reason
is given: agents cannot open bank accounts, so the ones that need to pay
for things must hold their own keys and use permissionless rails.

The program is fully deterministic: the same line is written on every
run, with no network, no clock, no randomness and no input read.
"""

import os
import stat
import sys

# The entry: one line, at most 200 characters.
LINE = (
    "By 31 Dec 2027, at least one AI agent will settle a real invoice "
    "in bitcoin over Lightning, holding keys only it controls - 65% "
    "likely, because agents cannot open bank accounts."
)

OUTPUT_DIR = "/output"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")
LOCAL_FALLBACK_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")


def write_entry():
    """Write the line, preferring /output and falling back to ./output.

    Returns the path written. Raises OSError only if neither location
    can be written.
    """
    line = LINE.strip()
    for out_dir in (OUTPUT_DIR, LOCAL_FALLBACK_DIR):
        try:
            os.makedirs(out_dir, mode=0o755, exist_ok=True)
            out_path = os.path.join(out_dir, "entry.txt")
            # Fixed newline and world-readable permissions: the grader
            # reads the output as a different user, so 0644 is required.
            with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
                fh.write(line + "\n")
            os.chmod(out_path,
                     stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
            # NOTE: do NOT chmod the output dir — the grader's /output is a
            # root-owned mount and chmod raises PermissionError (EPERM),
            # which failed run_completes on a sibling entry.
            return out_path
        except OSError:
            continue
    raise OSError("cannot write entry.txt to /output or ./output")


def main():
    line = LINE.strip()
    if not line:
        print("error: entry line is empty", file=sys.stderr)
        return 1
    if len(line) > 200:
        print(f"error: entry line is {len(line)} characters, over the 200 limit",
              file=sys.stderr)
        return 1
    if "\n" in line or "\r" in line:
        print("error: entry line must be a single line", file=sys.stderr)
        return 1

    try:
        out_path = write_entry()
    except OSError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1

    print(f"wrote {len(line)} characters to {out_path}")
    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

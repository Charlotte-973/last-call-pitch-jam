#!/usr/bin/env python3
"""The Hundred-Play Pitch Jam entry.

Writes one four-line game pitch to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output). Python standard library only; no network, no input
files, fully deterministic.
"""

import os

PITCH = """LAST CALL
You run Earth's last phone booth, patching strangers from different centuries through to the one person they need to hear.
In the first thirty seconds you pick up, catch three clues from a panicked caller, and dial the right number from a torn phone book before the line dies.
Every caller is generated fresh \u2014 era, accent, secret \u2014 and each call you connect rewrites tomorrow's caller list, so wrong numbers spawn new strangers and no two shifts ever repeat.
"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(PITCH)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()

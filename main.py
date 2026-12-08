"""Write the Milo animation formula to $MAKEFUN_OUTPUT_DIR/entry.txt.

Reads FORMULA.txt next to this file as raw bytes and copies it verbatim.
Pure standard library, deterministic, no network.
"""

import os
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "FORMULA.txt"), "rb") as f:
        data = f.read()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "wb") as f:
        f.write(data)
    return 0


if __name__ == "__main__":
    sys.exit(main())

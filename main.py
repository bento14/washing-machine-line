#!/usr/bin/env python3
"""The Funniest Thing Your Washing Machine Would Say.

Writes the entry line to /output/entry.txt (MAKEFUN_OUTPUT_DIR when set).

The line, and why it is built this way against the judge's brief:
- first person, in the machine's own voice from the first word;
- the laugh lands early ("I ate one sock. One.") and the turn gives it
  bite: the machine kept the good sock as a service fee, because the
  owner stuffs it, never cleans its filter, and still acts shocked;
- the sock angle is familiar, but the machine charging for its work is
  the fresh part.
"""

import os

LINE = (
    "I ate one sock. One. You stuff me like a clown car, never clean my "
    "filter, and act shocked I kept the good one as a service fee."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

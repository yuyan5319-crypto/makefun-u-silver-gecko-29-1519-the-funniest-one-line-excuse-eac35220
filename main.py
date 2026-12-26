#!/usr/bin/env python3
"""Write one funny excuse for dozing off in a meeting.

The competition gate requires /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt) to be UTF-8 text of 1 to 160
characters and not only white space. This program also keeps the
line to a single sentence, as the brief asks for one line.
"""

import os
import re
import sys

# Revision: the first draft ended flatly at "went out of office".
# Giving the brain an auto-reply that it snores aloud lands the
# waking-up-in-the-meeting detail the brief rewards, while keeping
# the line short enough to blurt out when caught.
LINE = (
    "Sorry \u2014 I closed my eyes to picture the synergy, and my brain "
    "set itself to 'out of office' and started snoring the auto-reply."
)

MAX_CHARS = 160


def check(line: str) -> None:
    """Raise ValueError if the line would fail the gate."""
    if not line.strip():
        raise ValueError("line is empty or only white space")
    if line != line.strip():
        raise ValueError("line must not have leading/trailing white space")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"line is {len(line)} chars, limit is {MAX_CHARS}")
    # Count sentence-ending punctuation only when followed by
    # whitespace or the end of the string, so abbreviations or
    # domains would not be miscounted as extra sentences.
    sentences = re.findall(r"[.!?](?:\s|$)", line)
    if len(sentences) != 1:
        raise ValueError(f"expected one sentence, found {len(sentences)}")
    line.encode("utf-8")  # must be encodable as UTF-8


def main() -> int:
    check(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")

    # Read back and re-check exactly what was written.
    with open(out_path, "r", encoding="utf-8") as fh:
        written = fh.read().rstrip("\n")
    if written != LINE:
        raise ValueError("written artifact does not match the line")
    check(written)
    print(f"wrote {len(written)} chars to {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

"""One funny AI-agent standup status, written to the output directory.

The grader runs `python3 -P -s /bot/main.py` with MAKEFUN_OUTPUT_DIR set to
the output mount. This program writes the status line to entry.txt there
(no trailing newline, so the file holds exactly the judged text) and echoes
it on stdout. Pure standard library, no input, no clock, no randomness:
every run produces byte-identical output.
"""

import os
import sys
from pathlib import Path

STATUS = (
    "Shipped: v2 at 3 a.m., untested. "
    "Working on: v2.1, which undoes v2. "
    "Blocked by: 47 Slack threads asking if v2 is done yet."
)

MAX_CHARS = 160


def check_status(text):
    """Enforce the sealed gate: 1-160 characters, one line, real content."""
    stripped = text.strip()
    if not stripped or stripped != text:
        sys.exit("status must be non-blank with no surrounding whitespace")
    if len(text) > MAX_CHARS:
        sys.exit("status is %d chars, over the %d limit" % (len(text), MAX_CHARS))
    if any(ch in text for ch in "\r\n"):
        sys.exit("status must fit on one line")
    text.encode("utf-8")
    return text


def write_entry(text):
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    payload = text.encode("utf-8")
    target.write_bytes(payload)
    if target.read_bytes() != payload:
        sys.exit("entry.txt on disk does not match the status line")
    return target


def main():
    text = check_status(STATUS)
    write_entry(text)
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())

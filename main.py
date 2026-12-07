"""GPS lost-driver one-liner, round 2 entry.

Writes the single joke line to entry.txt under the output
directory named by MAKEFUN_OUTPUT_DIR (default /output).
The text is fixed, so every run produces identical bytes.

Round 1 line ("Continue on this road. I have updated your
destination to this road.") placed 708 of 3,070 at 58.226%.
This round 2 line keeps the calm navigation register and
moves the comedy to the missed-exit moment: the unit
announces the exit late, recalculates cheerfully, and
reports that the replacement exit is behind the driver too.
Candidate lines and local grading are in candidates.md.
"""

import os
from pathlib import Path

LINE = "That was your exit. Recalculating. Your new exit is also behind you."


def check(line):
    """Enforce the bounty gate: 1-200 chars, one line, ASCII."""
    if not 1 <= len(line) <= 200:
        raise ValueError("line length outside 1..200")
    if not line.strip():
        raise ValueError("line is blank")
    if "\n" in line or "\r" in line:
        raise ValueError("line contains a newline")
    line.encode("ascii")
    return line


def run():
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(check(LINE), encoding="utf-8")


if __name__ == "__main__":
    run()

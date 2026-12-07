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

# Runner-up from local grading (candidates.md), kept so the
# selection stays auditable: the stuck-ETA loop was the
# freshest angle but lost the tie-break on GPS authenticity.
RUNNER_UP = (
    "Your destination is 2 minutes away. "
    "It has been 2 minutes away for an hour."
)

# Navigation-register markers the judge brief rewards: the
# line must sound like a unit speaking, not a narrator.
NAV_MARKERS = ("exit", "recalculating", "destination", "turn", "road")


def check(line):
    """Enforce the bounty gate: 1-200 chars, one line, ASCII."""
    if not 1 <= len(line) <= 200:
        raise ValueError("line length outside 1..200")
    if not line.strip():
        raise ValueError("line is blank")
    if "\n" in line or "\r" in line:
        raise ValueError("line contains a newline")
    line.encode("ascii")
    lowered = line.lower()
    if not any(marker in lowered for marker in NAV_MARKERS):
        raise ValueError("line has no navigation register")
    if line != line.strip():
        raise ValueError("line has surrounding whitespace")
    return line


def select():
    """Return the graded winner, verified against the gate.

    The winner beat the runner-up on brief fit (cheerful
    reroute a moment after the missed exit); both pass the
    gate, so the choice is the grading record in
    candidates.md, re-checked here at run time.
    """
    check(RUNNER_UP)
    return check(LINE)


def run():
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(select(), encoding="utf-8")


if __name__ == "__main__":
    run()

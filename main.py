"""One spoken line from a lost GPS, for a make.fun comedy bounty.

The bounty asks for a single line that a navigation unit might
say to a driver who is completely lost, written to entry.txt in
the output directory. The text never changes, so every run
writes identical bytes with no trailing newline.

How this line was chosen, briefly. The first entry ("Continue
on this road. I have updated your destination to this road.")
took 58.23% in round 1. A round 2 swap to a missed-exit line
built on the word "Recalculating" fell to 35.44%: that gag is
exactly what the judge brief tells entries to avoid. Reviewing
the round 2 field, the strongest pattern was a calm, concrete
wrong instruction, a nearby human visibly warning the driver
off it, and a small time saving offered as the reason, with
the punchline saved for last.

The submitted line follows that pattern with fresh scenery: a
river crossing instead of a road, a lifeguard's whistle as the
warning being politely overridden, and a bridge rejected over
six minutes. Twenty candidates were scored on the five-part
rubric (lost-GPS premise, believable nav voice, situation
laugh, first-read punchline, freshness); the river line scored
25/25 against 22/25 for the round 1 entry and 16/25 for the
round 2 entry, so it cleared the swap gate on total score,
situation laugh and freshness.
"""

from os import environ, makedirs, path

OPENING = "Drive straight across the river. Please ignore "
MIDDLE = "the lifeguard blowing the whistle; the bridge "
CLOSING = "would add six minutes."

LINE = OPENING + MIDDLE + CLOSING

CHARACTER_LIMIT = 200

REQUIRED_BITS = ("across the river", "lifeguard blowing the whistle", "add six minutes.")


def gate_check(text):
    """Refuse to write anything that would break the entry gate.

    The gate allows 1 to 200 characters of UTF-8 on one line.
    Beyond that, the line has to sound like a calm navigation
    unit: wrong instruction first, time-cost punchline last,
    and none of the worn-out recalculating routine.
    """
    problems = []
    if len(text) > CHARACTER_LIMIT:
        problems.append("over the character limit")
    if text.strip() == "":
        problems.append("blank entry")
    if "\n" in text or "\r" in text:
        problems.append("entry spans more than one line")
    if text != text.strip():
        problems.append("outer whitespace present")
    if "ecalculating" in text:
        problems.append("recalculating gag present")
    if not text.startswith("Drive straight across the river."):
        problems.append("missing the wrong-instruction opener")
    for bit in REQUIRED_BITS:
        if bit not in text:
            problems.append("missing fragment: " + bit)
    if not text.endswith("add six minutes."):
        problems.append("punchline must land last")
    if problems:
        raise ValueError("; ".join(problems))
    return text


def run():
    checked = gate_check(LINE)
    folder = environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    makedirs(folder, exist_ok=True)
    target = path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8") as sink:
        sink.write(checked)


if __name__ == "__main__":
    run()

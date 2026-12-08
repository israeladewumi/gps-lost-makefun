"""Entry for the make.fun bounty 'The GPS Has No Idea Where You Are'.

The program writes one joke line, spoken by a GPS to a completely
lost driver, to entry.txt in the output directory. The text is
fixed, so every run produces byte-identical output with no
trailing newline.

History on this bounty: v1 ("Continue on this road. I have
updated your destination to this road.") scored 58.23% in round 1;
v2 ("That was your exit. Recalculating. Your new exit is also
behind you.") scored 35.44% in round 2. The v2 swap hurt because
"Recalculating" is the well-worn GPS gag the judge brief asks
entries to avoid, while v1's deadpan bureaucratic confidence
scored better. The strongest field line seen in round 2 sends the
driver through a cornfield, tells them to ignore the farmer
waving both arms, and justifies it because returning to the road
would add three minutes: a concrete wrong instruction, a human
warning calmly overridden, and a time-saving justification as the
punchline.

This v3 challenger was picked from 20 scored candidates
(see ../gps-v3-candidates.md). Revisions on the winning line:

- Rev A: "Drive straight across the river. The water is shallow
  in my records from 2009." Strong punchline, but no human
  warning, so the being-lost laugh scored 4 of 5.
- Rev B: the records clause became a lifeguard blowing the
  whistle plus a bridge that would add six minutes. The visible
  warning being calmly overridden lifts the situation laugh to
  5 of 5, with the time cost landing last.
- Rev C: "blowing his whistle" became "blowing the whistle",
  and the opener stayed "Drive straight" rather than "Continue
  straight" so the line does not echo the cornfield opener.

Swap gate: on the five-criterion rubric (GPS-when-lost line,
real nav voice, situation laugh, first-read punchline,
freshness) v1 scores 22/25, v2 scores 16/25 and the cornfield
field reference scores 25/25. This line scores 25/25, beating
both standing entries on total, situation laugh and freshness,
so it is cleared for the parent to bundle and submit.
"""

import os

ENTRY_PARTS = [
    "Drive straight across the river. ",
    "Please ignore the lifeguard blowing the whistle; ",
    "the bridge would add six minutes.",
]

ENTRY = "".join(ENTRY_PARTS)

MAX_CHARACTERS = 200

REQUIRED_FRAGMENTS = [
    "Drive straight across the river.",
    "ignore the lifeguard blowing the whistle",
    "the bridge would add six minutes.",
]


def validate(text):
    """Check the entry against the gate before writing it out.

    The gate wants UTF-8 text of 1 to 200 characters. The judge
    brief also wants one spoken line from a calm navigation unit
    whose laugh comes from the being-lost situation, with the
    punchline landing last and no well-worn recalculating gag,
    so those points are checked here too.
    """
    if len(text) > MAX_CHARACTERS:
        raise ValueError("entry exceeds the character cap")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text:
        raise ValueError("entry must stay on one line")
    if text != text.strip():
        raise ValueError("entry must not carry outer whitespace")
    if "ecalculating" in text:
        raise ValueError("entry must avoid the recalculating gag")
    if not text.startswith("Drive straight across the river."):
        raise ValueError("entry must open with the wrong instruction")
    for fragment in REQUIRED_FRAGMENTS:
        if fragment not in text:
            raise ValueError("entry is missing: " + fragment)
    if not text.endswith("add six minutes."):
        raise ValueError("entry must close on the time-cost punchline")
    return text


def main():
    text = validate(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()

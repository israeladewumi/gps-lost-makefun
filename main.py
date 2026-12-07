"""Entry for the make.fun bounty 'The GPS Has No Idea Where You Are'.

The program writes one joke line to entry.txt in the output
directory. The line is fixed, so every run produces byte-identical
output. It is spoken in the voice of a GPS unit to a driver who
is completely lost: the unit keeps its calm, helpful register and
solves the problem by moving the destination to the road the
driver is already on. Candidate lines and the reasoning behind
the final pick are recorded in candidates.md.
"""

import os

ENTRY = "Continue on this road. I have updated your destination to this road."

MAX_CHARACTERS = 200


def validate(text):
    """Check the entry against the gate before writing it out.

    The gate wants UTF-8 text of 1 to 200 characters that is not
    only whitespace. The judge brief also wants one spoken line,
    so newlines are refused here, and the text is checked to be
    plain ASCII so the spoken line stays exactly as written.
    """
    if len(text) > MAX_CHARACTERS:
        raise ValueError("entry exceeds the character cap")
    if len(text) < 1:
        raise ValueError("entry must not be empty")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must stay on one line")
    text.encode("ascii")
    return text


def write_entry(text, output_dir):
    """Write the validated line to entry.txt inside output_dir."""
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(text)
    return output_path


def main():
    text = validate(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_entry(text, output_dir)


if __name__ == "__main__":
    main()

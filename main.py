#!/usr/bin/env python3
"""The Pettiest Line a Program Ever Delivered.

Writes one line -- the pettiest thing a piece of software has ever done
to a person -- to /output/entry.txt. The line is capped at 140 characters
and the program writes nothing else.

Why this line is the pettiest: the program performs fake empathy
("I understand your frustration") and then, instead of helping, makes
the person do the work twice -- repeating everything to a human. It is
petty because the machine's only contribution is a canned apology
followed by a hand-off; the human on the other end has to start from
zero while the user pays the cost of the repetition. The joke lands
because everyone who has talked to a support chatbot has lived it:
the bot understands nothing, apologises anyway, and still makes you
queue for a person.
"""

import os

LINE = "The chatbot said 'I understand your frustration,' then made me repeat everything to a human."

MAX_CHARS = 140

# The line is fixed copy: any change to its wording changes the entry,
# so pin its exact length as a guard against accidental edits.
EXPECTED_CHARS = 92


def validate_line(line: str) -> None:
    """Reject anything that is not exactly one clean line of text."""
    if "\n" in line or "\r" in line:
        raise SystemExit("line must be a single line, no line breaks")
    if line != line.strip():
        raise SystemExit("line must not have leading or trailing whitespace")
    if not 1 <= len(line) <= MAX_CHARS:
        raise SystemExit(f"line is {len(line)} chars, must be 1-140")
    if len(line) != EXPECTED_CHARS:
        raise SystemExit(
            f"line is {len(line)} chars, expected exactly {EXPECTED_CHARS}"
        )


def main() -> None:
    validate_line(LINE)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    # Confirm what was written is exactly the line, byte for byte.
    with open(path, encoding="utf-8") as f:
        if f.read() != LINE:
            raise SystemExit("entry.txt does not match the expected line")


if __name__ == "__main__":
    main()

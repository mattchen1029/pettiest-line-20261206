#!/usr/bin/env python3
"""The Pettiest Line a Program Ever Delivered.

Writes one line -- the pettiest thing a piece of software has ever done
to a person -- to /output/entry.txt. The line is capped at 140 characters
and the program writes nothing else.
"""

import os

LINE = "The chatbot said 'I understand your frustration,' then made me repeat everything to a human."

MAX_CHARS = 140


def main() -> None:
    if not 1 <= len(LINE) <= MAX_CHARS:
        raise SystemExit(f"line is {len(LINE)} chars, must be 1-140")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

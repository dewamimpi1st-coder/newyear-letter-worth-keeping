#!/usr/bin/env python3
"""Write a New Year letter from a student to a teacher.

The letter is kept as separate paragraphs so each part of it - the
nervous opening, the remembered moment, the thanks, the wish and the
sign-off - can be read and revised on its own.
"""

import os
import sys

GREETING = "Dear Mrs. Hart,"

PARAGRAPHS = [
    (
        "I am not very good at writing cards, so sorry if this is a bit "
        "messy. I just wanted to say thank you before the year ends."
    ),
    (
        "In October I nearly gave up on maths. I sat at the back and copied "
        "the answers from the board without understanding any of them. You "
        "must have noticed, because one day after class you asked me to "
        "stay, and instead of telling me off you drew the fractions on the "
        "whiteboard again, slower, with little pizzas. I still think about "
        "the pizzas when I get stuck. I got a B on the last test. It is the "
        "first B I have ever had in maths."
    ),
    (
        "I hope next year your new class listens the first time, so you do "
        "not have to repeat yourself so much. And I hope you get a proper "
        "holiday, not just marking."
    ),
    "Happy New Year, Mrs. Hart.",
]

SIGN_OFF = "From Daniel, Year 9 (the one by the window)"


def build_letter():
    """Assemble the greeting, paragraphs and sign-off into one letter."""
    lines = [GREETING, ""]
    for paragraph in PARAGRAPHS:
        lines.append(paragraph)
        lines.append("")
    lines.append(SIGN_OFF)
    return "\n".join(lines) + "\n"


def check_gate(text):
    """Mirror the bounty gate: UTF-8 text of 1 to 1000 characters."""
    if not text.strip():
        raise ValueError("letter is only white space")
    count = len(text)
    if count < 1 or count > 1000:
        raise ValueError(f"letter is {count} characters, outside 1..1000")
    text.encode("utf-8")
    return count


def output_path():
    """Where the grader reads the entry, overridable for local runs."""
    override = os.environ.get("ENTRY_OUTPUT")
    if override:
        return override
    return "/output/entry.txt"


def write_letter(path, text):
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)


def main():
    letter = build_letter()
    count = check_gate(letter)
    path = output_path()
    write_letter(path, letter)
    print(f"wrote {count} characters to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

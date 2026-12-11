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


def blank_separated(blocks):
    """Join text blocks with exactly one empty line between each pair."""
    joined = ""
    index = 0
    while index < len(blocks):
        if index > 0:
            joined += "\n\n"
        joined += blocks[index]
        index += 1
    return joined


def build_letter():
    """Assemble the greeting, paragraphs and sign-off into one letter."""
    blocks = [GREETING]
    blocks.extend(PARAGRAPHS)
    blocks.append(SIGN_OFF)
    return blank_separated(blocks) + "\n"


MIN_CHARS = 1
MAX_CHARS = 1000


def check_gate(text):
    """Mirror the bounty gate: UTF-8 text of 1 to 1000 characters."""
    count = len(text)
    problems = []
    if text.strip() == "":
        problems.append("letter is only white space")
    if not MIN_CHARS <= count <= MAX_CHARS:
        problems.append(f"letter is {count} characters, outside 1..1000")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        problems.append("letter is not encodable as UTF-8")
    if problems:
        raise ValueError("; ".join(problems))
    return count


DEFAULT_OUTPUT = "/output/entry.txt"


def output_path():
    """Where the grader reads the entry, overridable for local runs."""
    return os.environ.get("ENTRY_OUTPUT") or DEFAULT_OUTPUT


def ensure_folder(path):
    """Create the parent folder of path when it has one."""
    folder = os.path.dirname(path)
    if folder and not os.path.isdir(folder):
        os.makedirs(folder, exist_ok=True)
    return folder


def write_letter(path, text):
    ensure_folder(path)
    handle = open(path, "w", encoding="utf-8", newline="\n")
    try:
        handle.write(text)
    finally:
        handle.close()


def main():
    letter = build_letter()
    try:
        count = check_gate(letter)
    except ValueError as error:
        print(f"gate check failed: {error}", file=sys.stderr)
        return 1
    path = output_path()
    write_letter(path, letter)
    print(f"wrote {count} characters to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

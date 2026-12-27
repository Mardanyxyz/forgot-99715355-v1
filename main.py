"""Forgot-password excuse entry.

The excuse is a confidentiality joke: the password was reset in the
dentist's chair, so remembering it is now a matter between the speaker,
the hygienist, and one numbed left cheek. The personal detail is the
specific cheek; the twist lands in the final clause.
"""

import os

LINE = (
    "I reset it in the dentist's chair, so it is now legally between "
    "me, the hygienist, and my numbed left cheek."
)

MAX_CHARS = 140


def output_path():
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    return os.path.join(output_dir, "entry.txt")


def validate(line):
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError("line must be 1..140 characters")
    if not line.strip():
        raise ValueError("line must not be only whitespace")
    return line


def main():
    line = validate(LINE)
    if len(line.encode("utf-8")) > 4 * MAX_CHARS:
        raise ValueError("encoded line is implausibly long")
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")


if __name__ == "__main__":
    main()

"""Write the entry line for make.fun's "The Worst Excuse for Replying k to a
Three-Paragraph Message" bounty to $MAKEFUN_OUTPUT_DIR/entry.txt.

The line is checked before it is written — blank, single line, printable,
length, no padding — so a failure names the exact gate rule that broke. The
write is verified too: entry.txt is read back and the run refuses to finish
unless the bytes on disk match the checked line exactly.
"""

import os
import sys

LINE = (
    "I read all three paragraphs, drafted a perfect reply in my head, "
    "then my thumb staged a coup and sent only the k."
)

MIN_CHARS = 1
MAX_CHARS = 280


def check_blank(line):
    if not line.strip():
        raise ValueError("gate: entry is blank (only white space)")


def check_single_line(line):
    if "\n" in line or "\r" in line:
        raise ValueError("gate: entry must be a single line")


def check_printable(line):
    if not line.isprintable():
        raise ValueError("gate: entry holds a non-printable character")


def check_length(line):
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        raise ValueError(
            f"gate: entry is {len(line)} characters (must be {MIN_CHARS}-{MAX_CHARS})"
        )


def check_no_padding(line):
    if line != line.strip():
        raise ValueError("gate: entry has leading or trailing white space")


def main():
    for check in (
        check_blank,
        check_single_line,
        check_printable,
        check_length,
        check_no_padding,
    ):
        check(LINE)

    out_dir = os.getenv("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)

    with open(path, encoding="utf-8") as handle:
        written = handle.read()
    if written != LINE:
        raise ValueError("verify: entry.txt on disk does not match the checked line")

    print(f"characters: {len(LINE)}")
    print(f"words: {len(LINE.split())}")
    print(f"wrote {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

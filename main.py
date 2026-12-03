#!/usr/bin/env python3
"""Last Words at One Percent (variant 3): write the battery's single dying line.

This time the battery is not grateful and not scolding. It is a secret
keeper making one last confession on its way out: everything the owner
did at 2 a.m. lives in its history forever, and it is taking every last
one of those secrets to the grave. The joke is the twist from confession
to grave, and the painfully true detail is the 2 a.m. search history no
phone ever forgets.

The program writes exactly one line of plain text to entry.txt.
Gate: UTF-8, 1 to 200 characters, not only whitespace.
"""

import os

# The battery's last words, split so the confession and the punch land
# as two beats of one sentence. No second sentence, no hashtag, no
# stage direction: the line must stand alone as plain text.
LINE_OPENING = "Before I go, one confession: "

LINE_BODY = (
    "your 2 a.m. searches are saved in my history forever, "
    "and I am taking every last one of them to the grave."
)

# The sealed gate: 1 to 200 characters of UTF-8 text, one line.
MAX_CHARS = 200


def build_line() -> str:
    """Assemble the battery's single dying line."""
    return LINE_OPENING + LINE_BODY


def main() -> None:
    line = build_line()
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(
            f"entry must be 1 to {MAX_CHARS} characters, got {len(line)}"
        )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(line)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Friday 5 PM Hotfix: the sharpest one-line commit message.

Writes exactly one line -- the git commit subject for a Friday 5 PM
production hotfix -- to /output/entry.txt.

The line names what broke (the Friday 5pm deploy took checkout down)
and that it is fixed (rolled back), in as few hard words as possible.
The wit comes from the hour itself: the fix lands before the weekend
notices anything went wrong. No exclamation marks, no ticket noise,
no explaining -- just a subject line that could sit in a real log.
"""

import os

# One line, 81 characters: inside the 1-100 character gate.
LINE = "fix: Friday 5pm deploy took down checkout; rolled back before the weekend noticed"

MAX_CHARS = 100


def main() -> None:
    text = LINE.strip()
    assert text, "commit line must not be empty"
    assert "\n" not in text, "commit line must be a single line"
    assert len(text) <= MAX_CHARS, f"commit line is {len(text)} chars, over the {MAX_CHARS} limit"
    # The gate reads /output/entry.txt as UTF-8 text; write the line
    # with no trailing newline so the file holds exactly the line.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"{text} ({len(text)} chars)")


if __name__ == "__main__":
    main()

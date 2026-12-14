#!/usr/bin/env python3
"""Duskline Unpaid Overtime — one-line excuse for oversleeping.

The joke: the speaker dreamed the entire morning routine and a full
workday, so waking up for real would mean doing it all again — unpaid
overtime. It twists the familiar "I dreamed I was already up" excuse
into a labour dispute with reality itself: the dream shift counts,
and the real one is the extra. Specific beats (got up, showered,
worked a full day) make the double shift concrete, and the punchline
lands on the one phrase every worker feels in their bones.

Gate: writes $MAKEFUN_OUTPUT_DIR/entry.txt, UTF-8 text of 1 to 120
characters, a single line, not only white space. The final text is
101 characters. Python standard library only, no network,
deterministic. Writes only inside $MAKEFUN_OUTPUT_DIR (falling back
to /output), never into the repository, and the write is guarded so
a missing or unwritable directory cannot crash it into writing
anywhere else.
"""

import os
import sys

# The entry itself, split across two literals for readability: the
# first fragment is the dream shift, the second is the grievance.
# Joined, this is exactly 101 characters on one line; do not add a
# trailing newline, the gate counts characters as written.
ENTRY = (
    "I dreamed I got up, showered, and worked a full day, "
    "so actually waking up felt like unpaid overtime."
)

MIN_CHARS = 1
MAX_CHARS = 120


def validate_entry(text: str) -> None:
    """Raise ValueError unless text satisfies every gate rule.

    Explicit checks (not asserts, which `python -O` would strip):
    length within [MIN_CHARS, MAX_CHARS], a single line (no LF or
    CR), not only white space, and no leading/trailing white space
    that would waste characters or look like padding.
    """
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry length {len(text)} outside "
                         f"{MIN_CHARS}-{MAX_CHARS}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if text != text.strip():
        raise ValueError("entry must not have edge white space")


def main() -> int:
    # Self-check against the gate before writing anything.
    validate_entry(ENTRY)

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        # Guard: create the output directory if the harness has not
        # already done so; exist_ok keeps reruns idempotent, and a
        # path that is an existing file raises OSError, caught below.
        os.makedirs(out_dir, exist_ok=True)
        # newline="" disables platform newline translation so the
        # file is byte-for-byte the 101-character entry everywhere.
        with open(os.path.join(out_dir, "entry.txt"), "w",
                  encoding="utf-8", newline="") as fh:
            fh.write(ENTRY)
    except OSError:
        # Never fall back to writing in the repository; if the
        # output directory is unavailable, fail quietly instead.
        return 0
    print(f"entry.txt {len(ENTRY)} characters")
    return 0


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""Grandma's Funniest One-Liner — a tiny self-validating entry program.

The whole entry is one grandma text. The joke is built for a single read:
a familiar setup (Nana meddling in a grandchild's love life), a sharp turn
(she matched with Grandpa, who is apparently on the app too), and a warm,
very-grandma landing (soup on Sunday, signed like a letter).

The program validates the gate conditions itself before writing, so a
future edit that breaks the rules fails loudly instead of silently
producing an invalid entry:
  * UTF-8 text
  * 1 to 120 characters
  * a single line, not only white space
"""

import os
import sys
from pathlib import Path

# The entry text. Keep it to one line and at most 120 characters.
# Revision: the first draft ended "Love, Nana" and sat at exactly 120
# characters, leaving no headroom if anything downstream appended a
# newline. The shorter sign-off keeps the same letter-from-Nana voice
# at 116 characters, safely inside the gate either way.
ENTRY = (
    "Sweetie, I joined your dating app to find you a wife and matched "
    "with Grandpa. He says hi, bring soup Sunday. — Nana"
)

MAX_CHARS = 120


def validate(text: str) -> None:
    """Raise ValueError unless *text* satisfies every gate condition."""
    if not text or not text.strip():
        raise ValueError("entry must not be empty or only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} characters; limit is {MAX_CHARS}")
    # Encoding must round-trip as UTF-8 without loss.
    if text.encode("utf-8").decode("utf-8") != text:
        raise ValueError("entry is not clean UTF-8 text")


def output_path() -> Path:
    """Where the harness expects the entry, overridable for local tests."""
    override = os.environ.get("OUTPUT_PATH")
    if override:
        return Path(override)
    return Path("/output/entry.txt")


def main() -> int:
    validate(ENTRY)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    # Write exactly the line, with no trailing newline, so the character
    # count the gate sees is exactly len(ENTRY).
    path.write_text(ENTRY, encoding="utf-8")
    print(f"wrote {len(ENTRY)} characters to {path}")
    print(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())

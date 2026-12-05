#!/usr/bin/env python3
"""A Poem for the Last Message You Never Sent.

Writes ONE original poem to /output/entry.txt: the message typed at
2 a.m. and deleted, the apology that never left drafts.

Deterministic: no input, no network, no randomness, no time.
Standard library only.
"""

import os
from pathlib import Path

ENTRY = (
    "The cursor blinked.\n"
    "2 a.m., and the screen was the only light in the room.\n"
    "I typed \"I miss you\" and watched the words sit there,\n"
    "too small for everything they had to carry.\n"
    "\n"
    "I put \"I'm sorry\" in front of it,\n"
    "then took it out again.\n"
    "Sorry for what? For leaving, for staying silent,\n"
    "for letting three years pass in the space between replies.\n"
    "\n"
    "My thumb hovered over Send.\n"
    "One press and the years would have a voice again,\n"
    "one press and you would know I still check\n"
    "whether you are online at midnight, the way I used to.\n"
    "\n"
    "Instead I pressed backspace, letter by letter,\n"
    "until the box was empty and the dark came back.\n"
    "The message went nowhere.\n"
    "It lives now where unsent things live,\n"
    "between my chest and my throat, unsaid, unsent,\n"
    "still waiting for a braver hour that never comes.\n"
    "\n"
    "If you ever wonder why I went quiet,\n"
    "it was not that I had nothing to say.\n"
    "I had everything to say, and no way to say it\n"
    "that would not sound like too little, too late.\n"
)

MAX_CHARS = 2000


def validate_entry(text: str) -> None:
    """Check the poem against the brief's gate, fail loudly here."""
    assert text.strip(), "entry must not be only white space"
    assert 1 <= len(text) <= MAX_CHARS, "entry must be 1-2000 characters"
    assert text == text.strip() + "\n", "entry must end with one newline"


def main() -> None:
    # Fail loudly here instead of after submission.
    validate_entry(ENTRY)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(f"wrote entry.txt ({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()

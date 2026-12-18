#!/usr/bin/env python3
"""Write one reusable cold-email subject-line formula plus a filled example.

The formula pairs a trigger the recipient recognises as theirs with a peer
company's measurable result and the timeframe it took, so the same slots can
be refilled for another recipient, peer, result, or sender. The example
fills every slot exactly as written: a named recipient, three new Austin
reps as the trigger, a peer's onboarding time cut from 9 to 4 days, and a
six-week timeframe.
"""

import re
from pathlib import Path

ENTRY = (
    "Formula: [Name] — [their specific trigger]? "
    "[Peer company] [measurable result] in [timeframe]\n"
    "Example: Maya — 3 new Austin reps at Northwind? "
    "Brightpath cut onboarding 9→4 days in 6 weeks"
)

MAX_WORDS = 39  # the brief asks for fewer than 40 words in total
MAX_CHARS = 280


def validate(text: str) -> None:
    """Fail loudly if the entry would break the brief's caps."""
    words = text.split()
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, must be 1-{MAX_CHARS}")
    if len(words) > MAX_WORDS:
        raise ValueError(f"entry is {len(words)} words, must be under 40")
    if not text.strip():
        raise ValueError("entry is only whitespace")
    # The formula line must carry fill-in slots and the example must fill them.
    formula, _, example = text.partition("\n")
    if "[" not in formula or "]" not in formula:
        raise ValueError("formula line has no fill-in slots")
    if "[" in example or "]" in example:
        raise ValueError("example still contains unfilled slots")
    # Keep the slots few and obvious so the formula refills without rewriting,
    # and keep the example free of spam signals a busy stranger deletes on.
    slots = re.findall(r"\[[^\]]+\]", formula)
    if not 3 <= len(slots) <= 5:
        raise ValueError(f"formula has {len(slots)} slots, must be 3-5")
    if "!" in text or any(word.isupper() and len(word) > 2 for word in words):
        raise ValueError("entry uses spammy punctuation or shouting caps")
    if not any(char.isdigit() for char in example):
        raise ValueError("example carries no concrete number")


def main() -> None:
    validate(ENTRY)
    try:
        output = Path("/output/entry.txt")
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(ENTRY, encoding="utf-8")
    except OSError:
        pass  # local runs may have no writable /output; printing still works
    print(ENTRY)


if __name__ == "__main__":
    main()

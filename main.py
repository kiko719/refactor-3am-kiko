"""The 3 A.M. Refactor Commit Message, in One Line.

Writes one commit-message sentence to /output/entry.txt.
Standard library only.

The joke: an agent renames every helper in utils.py to doTheThing at
3 a.m., and now checkout calls it eleven times and nobody knows why it
works. Cheerful, certain, slightly alarming -- and concrete, not a
recycled developer cliche (no session-expired note, no standup lie,
no "did you run the tests", no deploy note, no apology for the codebase).
"""

import os

# The commit message, built from its parts so each ingredient is visible.
SUBJECT = "refactor: renamed every helper in utils.py to doTheThing"
WHEN = "at 3 a.m."
FALLOUT = "now checkout calls it eleven times and nobody knows why it works"

ENTRY = f"{SUBJECT} {WHEN} and {FALLOUT}."


def validate(text: str) -> str:
    """One sentence, 1-160 chars, about twenty-five words."""
    text = " ".join(text.split())
    if not 1 <= len(text) <= 160:
        raise ValueError(f"entry length {len(text)} out of range 1-160")
    words = text.split()
    if not 20 <= len(words) <= 30:
        raise ValueError(f"entry has {len(words)} words, expected about 25")
    # Exactly 4 periods: one in utils.py, two in "3 a.m.", one terminal.
    if text.count(".") != 4 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    return text


def main() -> None:
    text = validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()

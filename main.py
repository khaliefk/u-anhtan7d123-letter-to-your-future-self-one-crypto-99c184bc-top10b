#!/usr/bin/env python3
"""Build the future-self letter and store it as the bounty entry.

The letter is assembled from fixed parts in a fixed order, so every
run produces the same bytes. Only the standard library is used.
"""

from pathlib import Path

# Each part is one beat of the letter: the leak, the sale, the price
# move, the teasing, the choice made again, the habit that followed,
# the sign-off, and the postscript.
PARTS = (
    "Dear future me, in November 2021 rain came through Mum's kitchen roof into a bucket by the stove, so I sold the coins I had held for two years and paid for a new roof.",
    "By Christmas they were worth three times more.",
    "The group chat called me paper hands.",
    "I would sell again, at the same price, on the same wet morning.",
    "Now every coin I buy gets a job written beside it: roof, school, buffer.",
    "Money with a job is harder to panic about.",
    "Love, past you.",
    "P.S. Mum's kitchen is still dry.",
)

MIN_CHARS = 1
MAX_CHARS = 500


def build_letter():
    """Join the parts with single spaces into one paragraph."""
    return " ".join(PARTS)


def check_gate(text):
    """Raise ValueError unless the text passes every gate rule.

    Rules: 1-500 characters, not only whitespace, plain UTF-8 with
    no newline and no padding at either end, and the letter keeps
    its salutation, sign-off, and closing postscript.
    """
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(
            "entry length %d outside %d-%d" % (len(text), MIN_CHARS, MAX_CHARS)
        )
    if not text.strip():
        raise ValueError("entry is only whitespace")
    if text != text.strip() or "\n" in text or "\r" in text:
        raise ValueError("entry must be one unpadded line")
    text.encode("utf-8").decode("utf-8")  # UTF-8 round trip must hold
    if not text.startswith("Dear future me,"):
        raise ValueError("entry lost its salutation")
    if "Love, past you." not in text:
        raise ValueError("entry lost its sign-off")
    if not text.endswith("dry."):
        raise ValueError("entry lost its closing postscript")


def store(text):
    """Write the exact UTF-8 bytes to the entry file.

    The gate reads /output/entry.txt, so that path is tried first.
    Any OS-level failure there (missing folder, no permission)
    drops back to ./entry.txt beside the script.
    """
    payload = text.encode("utf-8")
    primary = Path("/output/entry.txt")
    fallback = Path("./entry.txt")
    try:
        primary.parent.mkdir(parents=True, exist_ok=True)
        primary.write_bytes(payload)
        return primary
    except OSError:
        fallback.write_bytes(payload)
        return fallback


def main():
    letter = build_letter()
    check_gate(letter)
    written_to = store(letter)
    print("wrote %d chars to %s" % (len(letter), written_to))


if __name__ == "__main__":
    main()

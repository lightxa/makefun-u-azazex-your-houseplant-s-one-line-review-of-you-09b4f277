#!/usr/bin/env python3
"""Your Houseplant's One-Line Review of You.

Entrypoint for make.fun competition
u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277.

Writes one line to /output/entry.txt: the one-line performance review
the houseplant would give its caretaker, in the plant's own voice.

Pure stdlib, deterministic, no network. The line is fixed text chosen
for the judge's brief, in order: plant voice first, then comic timing,
then originality, then economy of words.
"""

import os

# The review. One concrete, specific detail beats a generic complaint:
# a guilt-driven watering schedule, the darkest corner of the room,
# and a leaf quitting as the punchline. "My human" keeps the voice
# firmly on the plant's side of the pot, and the two-star rating
# frames the whole line as a review, not a rant.
ENTRY = (
    "Two stars. My human waters me on a guilt schedule, keeps me "
    "in the darkest corner, and acts shocked every time a leaf quits."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 199


def validate(text: str) -> str:
    """Gate check, mirroring the competition gate: 1-199 chars, not blank."""
    if not (1 <= len(text) <= MAX_CHARS):
        raise ValueError(f"entry is {len(text)} chars, must be 1-{MAX_CHARS}")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    return text


def main() -> None:
    text = validate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()

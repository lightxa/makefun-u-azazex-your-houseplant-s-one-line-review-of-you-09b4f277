"""Houseplant's one-line review of its human caretaker.

Writes the review to /output/entry.txt. Deterministic, stdlib only,
no network at runtime.
"""

from pathlib import Path

REVIEW = (
    "Zero stars. My human bought a replacement plant instead of watering me, "
    "and now I watch the new one get the sunlight I spent a year begging for."
)


def main() -> None:
    if not 1 <= len(REVIEW) <= 199:
        raise ValueError(f"review is {len(REVIEW)} characters, must be 1-199")
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(REVIEW, encoding="utf-8")


if __name__ == "__main__":
    main()

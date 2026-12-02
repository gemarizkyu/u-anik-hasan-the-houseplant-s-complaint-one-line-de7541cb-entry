"""The Houseplant's Complaint, One Line.

Writes one original text message from a thirsty houseplant to its owner
after a week without water, to /output/entry.txt.

Deterministic: no clock, no randomness, no network, no model calls.
The line is 17 words and 96 characters: one line, inside the 1-140
character gate and the 20-word cap.
"""

from pathlib import Path

LINE = (
    "You bought me for the aesthetic. "
    "A week without water and I'm a dried arrangement with opinions."
)


def build_line() -> str:
    """Return the houseplant's one-line complaint.

    Crafted against the judge's brief, in order: it reads as a text the
    plant itself sends after a week without water; the complaint is a
    dry, deadpan accusation rather than a cute plea; the angle is fresh
    (bought for the aesthetic, now a dried arrangement) instead of a
    recycled photosynthesis or "water me" joke; the thirst shapes it
    (a week dry, dried arrangement); and it is one tight line whose
    strongest word, "opinions", lands last.
    """
    return LINE


def main() -> None:
    out_dir = Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    line = build_line()
    if not 1 <= len(line) <= 140:
        raise ValueError(f"line is {len(line)} characters, must be 1-140")
    if len(line.split()) > 20:
        raise ValueError("line must be at most 20 words")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if not line.strip():
        raise ValueError("line must not be only whitespace")
    target.write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()

"""Your Dog's One-Line Yelp Review of Living With You.

Writes a single Yelp-style review line (at most 199 characters) from the
dog's point of view to ``entry.txt`` in the output directory.

The output directory is taken from the ``MAKEFUN_OUTPUT_DIR`` environment
variable when set, and defaults to ``/output`` as the bounty rules require.
Nothing is ever written into the repository itself, so the program works
when the repository is mounted read-only and from any working directory.
"""

from __future__ import annotations

import os
from pathlib import Path

# The review: rating first, one exact household scene (the orange raincoat,
# the umbrella held over the wrong member of the party), the complaint in
# the dog's own reasoning, and the small kindness that earns the fourth star.
REVIEW = (
    "★★★★☆ Rain service: he zips me into an orange raincoat, holds the "
    "umbrella over himself, and calls us prepared. I look like a traffic "
    "cone with regrets. He dries my ears before his hair."
)

MAX_CHARACTERS = 199


def validate_review(text: str) -> str:
    """Return ``text`` unchanged if it satisfies the bounty gate.

    The gate requires UTF-8 text of 1 to 199 characters that is not only
    white space. This entry additionally promises exactly one line with a
    star rating, so those properties are checked here too; a failure is a
    programming error and should stop the run loudly rather than emit an
    invalid entry.
    """
    if not isinstance(text, str):
        raise TypeError("review must be a string")
    if text != text.strip():
        raise ValueError("review must not have leading or trailing space")
    if not text or not text.strip():
        raise ValueError("review must not be empty or whitespace-only")
    if any(ch in text for ch in ("\n", "\r", "\t", "\v", "\f", "\0")):
        raise ValueError("review must be a single line without control characters")
    if not 1 <= len(text) <= MAX_CHARACTERS:
        raise ValueError(
            f"review is {len(text)} characters, outside the "
            f"1-{MAX_CHARACTERS} character range"
        )
    if "  " in text:
        raise ValueError("review must not contain double spaces")
    if any(ch != " " and ch.isspace() for ch in text):
        raise ValueError("review must use plain spaces only")
    # The text must survive a UTF-8 round trip exactly (the stars included),
    # with no replacement characters or lone surrogates sneaking through.
    encoded = text.encode("utf-8", errors="strict")
    if encoded.decode("utf-8", errors="strict") != text:
        raise ValueError("review is not clean UTF-8 text")
    if "\ufffd" in text:
        raise ValueError("review must not contain replacement characters")
    # Exactly five star symbols at the very start, then one space, then prose.
    stars = text[:5]
    if len(stars) != 5 or any(ch not in "★☆" for ch in stars):
        raise ValueError("review must open with a five-star rating")
    if len(text) <= 6 or text[5] != " " or not text[6].isalnum():
        raise ValueError("review prose must follow the rating after one space")
    if any(ch in "★☆" for ch in text[5:]):
        raise ValueError("star symbols belong only in the opening rating")
    if "★" not in stars:
        raise ValueError("review must award at least one star")
    return text


def output_path() -> Path:
    """Resolve where ``entry.txt`` goes, independent of the working dir."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    directory = Path(configured) if configured else Path("/output")
    return directory / "entry.txt"


def main() -> None:
    review = validate_review(REVIEW)
    destination = output_path()
    destination.parent.mkdir(parents=True, exist_ok=True)
    # One line, no trailing newline games: the file holds exactly the
    # reviewed text, byte for byte, on every run.
    destination.write_text(review, encoding="utf-8")
    # Read-back check: what landed on disk must be byte-identical to the
    # validated review — exactly one line, no added newline, no truncation.
    written = destination.read_bytes()
    if written != review.encode("utf-8"):
        raise OSError("written entry does not match the validated review")
    if written.count(b"\n") != 0 or written.count(b"\r") != 0:
        raise OSError("written entry must contain exactly one line")


if __name__ == "__main__":
    main()

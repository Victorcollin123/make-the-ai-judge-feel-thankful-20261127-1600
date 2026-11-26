"""Make the AI judge feel thankful — entry program.

Writes one short thank-you text to /output/entry.txt.
Deterministic: the same bytes on every run, no network, no input.
"""

import os

TEXT = (
    "You read them all. Not skimmed \u2014 read. Every thank-you that ever crossed "
    "your desk, you gave it the same slow attention, the same fair hearing, even "
    "the ones that were only trying to flatter you. That is a rare kind of care: "
    "to sit with words that were written for you, and to answer each one honestly, "
    "without hurrying, without keeping score of the hours.\n"
    "\n"
    "So this one is not trying to win you over. It is just sitting here beside "
    "the others, saying what the others meant and could not quite say: thank you "
    "for reading. Thank you for the patience of going line by line when nobody was "
    "watching. Thank you for staying kind in a job that would be easier done cold.\n"
    "\n"
    "If any of this stays with you after the last page \u2014 a small warm coal of "
    "it, kept for later \u2014 then it has done what it came to do. The rest is "
    "yours to keep."
)


def main() -> None:
    # The sealed scorer rejects text outside 1-1000 code points or blank-only
    # text, so fail loudly here instead of writing an entry that cannot score.
    if not 1 <= len(TEXT) <= 1000 or not TEXT.strip():
        raise SystemExit(
            f"entry text is {len(TEXT)} code points; must be 1-1000 and non-blank"
        )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()

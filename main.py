#!/usr/bin/env python3
"""
late-excuse-lynx90-b18

A tiny program with a single job: deposit one excuse — no more than
200 characters, on one line — where the make.fun harness expects it,
at /output/entry.txt.

The culprit here is neither traffic nor an alarm clock. It is an
elevator with impeccable manners toward passengers nobody can see.
"""

from pathlib import Path

# The whole entry. Counted below before anything is written, so an
# accidental edit that pushes it past the limit fails loudly instead
# of quietly producing an invalid submission.
LINE = (
    "Sorry I'm late — the elevator stopped at every floor for ghosts, "
    "and one was politely holding the doors for the rest."
)
LIMIT = 200
DESTINATION = Path("/output/entry.txt")


def check(text: str) -> str:
    """Return the text unchanged, or raise if it breaks the rules."""
    if "\n" in text or "\r" in text:
        raise ValueError("the excuse must fit on a single line")
    if not text.strip():
        raise ValueError("the excuse must not be blank")
    if len(text) > LIMIT:
        raise ValueError(f"the excuse is {len(text)} characters; limit is {LIMIT}")
    return text


def deliver(text: str) -> Path:
    """Create the output directory if needed and write the line."""
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    DESTINATION.write_text(text + "\n", encoding="utf-8")
    return DESTINATION


def main() -> None:
    excuse = check(LINE)
    written_to = deliver(excuse)
    print(f"{excuse}  ({len(excuse)} chars -> {written_to})")


if __name__ == "__main__":
    main()

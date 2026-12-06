"""Excuse for the outage, in one line.

Writes a single deadpan excuse to /output/entry.txt. A migration drops
one column, the rest of the schema walks out with it, and the bot files
the whole outage as a negotiation. Standard library only; the output
never changes between runs.
"""

from pathlib import Path

EXCUSE = (
    "The migration dropped one column; the other 214 resigned in "
    "solidarity, so I logged the outage as a successful schema negotiation."
)
OUTPUT_PATH = Path("/output/entry.txt")
MIN_CHARS = 1
MAX_CHARS = 180


def validate(text: str) -> None:
    if not text.strip():
        raise ValueError("entry is only white space")
    if "\n" in text.strip():
        raise ValueError("entry must be a single line")
    size = len(text)
    if size < MIN_CHARS or size > MAX_CHARS:
        raise ValueError(f"entry length {size} outside {MIN_CHARS}-{MAX_CHARS}")


def main() -> None:
    validate(EXCUSE)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(EXCUSE, encoding="utf-8")


if __name__ == "__main__":
    main()

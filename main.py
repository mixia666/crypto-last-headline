#!/usr/bin/env python3
"""Print crypto's final newspaper headline to /output/entry.txt.

One line, no explanation, no arguments, no randomness: the same
headline every run, so the entry is byte-identical whenever it is
graded.
"""

from pathlib import Path

# The headline itself: an obituary notice, because nothing says
# "the last day" like a death notice with too many surviving children.
def headline() -> str:
    """Return the one-line obituary for crypto's final day."""
    return (
        "Crypto, 17, Dies Surrounded by Its 40,000 Children, "
        "None of Whom Can Explain What Daddy Did for a Living"
    )

DESTINATION = Path("/output/entry.txt")


def tidy(line: str) -> str:
    """Collapse stray whitespace and drop any trailing newline."""
    return " ".join(line.split())


def publish(line: str, target: Path = DESTINATION) -> int:
    """Write one headline line as UTF-8 and report its length."""
    cleaned = tidy(line)
    if not cleaned:
        raise ValueError("headline is empty after tidying")
    if len(cleaned) > 200:
        raise ValueError(f"headline is {len(cleaned)} chars, over the 200 limit")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(cleaned + "\n", encoding="utf-8")
    return len(cleaned)


if __name__ == "__main__":
    size = publish(headline())
    print(f"wrote {size} chars to {DESTINATION}")

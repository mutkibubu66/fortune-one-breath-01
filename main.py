#!/usr/bin/env python3
"""Write one fortune-cookie line for a person living in 2026.

Pure standard library, no network. Writes the line to /output/entry.txt
and prints it to stdout.

The fortune speaks to a life of screens, speed and uncertainty: the feed
can wait, one slow breath is enough, and the luck being chased is not
running away — it turns around to find the reader once they stop rushing.
"""

import os

OUTPUT_PATH = "/output/entry.txt"

def get_fortune() -> str:
    """Return the entry line: a single-sentence fortune for 2026."""
    return (
        "The feed can wait: one slow breath, and the luck "
        "you chased turns to find you."
    )


FORTUNE = get_fortune()


def validate(line: str) -> None:
    """Enforce the gate: 1-80 chars, exactly one non-blank UTF-8 line."""
    if line != line.strip():
        raise ValueError("entry must have no leading/trailing whitespace")
    if len(line.splitlines()) != 1:
        raise ValueError("entry must be exactly one line")
    if not 1 <= len(line) <= 80:
        raise ValueError("entry line must be 1-80 characters")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    # A fortune is a single sentence: one terminal period, at the end.
    assert line.endswith("."), "entry must end with a single sentence period"
    assert line.count(".") == 1, "entry must be exactly one sentence"
    line.encode("utf-8")  # must be valid UTF-8


def main() -> None:
    validate(FORTUNE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(FORTUNE + "\n")
    print(FORTUNE)


if __name__ == "__main__":
    main()

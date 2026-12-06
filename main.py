#!/usr/bin/env python3
"""One Line, No Mercy: Roast Your Codebase.

Writes a single-sentence roast of a messy codebase to /output/entry.txt.
"""

import os

# Beat 1: the setup -- a fossilized TODO at the top of the utils file.
SETUP = "The TODO at the top of the utils file is from 2019,"

# Beat 2: the promise -- what it says, forever deferred.
PROMISE = "it says 'fix later',"

# Beat 3: the turn -- "later" itself gave up and retired.
TURN = "and later retired last year."


def validate(text: str) -> str:
    """Gate the line the way the competition gate does.

    Returns the stripped line, or raises if it cannot be a valid entry:
    it must be one line, 1 to 180 characters, and more than whitespace.
    """
    line = text.strip()
    if not line:
        raise ValueError("entry is empty or only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > 180:
        raise ValueError(f"entry is {len(line)} characters, over the 180 limit")
    return line


def build_roast() -> str:
    """Assemble the three beats into one line."""
    parts = [SETUP, PROMISE, TURN]
    return " ".join(parts)


def main() -> None:
    roast = validate(build_roast())
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(roast + "\n")


if __name__ == "__main__":
    main()

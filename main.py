#!/usr/bin/env python3
"""One-line tech roast: prints a single sharp joke about AI and developers."""

import os

# The joke lands on the reversal: AI promised to replace developers, but
# instead it only made their two least-loved traits — bugs and apologies —
# faster and politer.
SETUP = "AI was supposed to replace developers, "
PUNCHLINE = "but so far it just writes the bug faster and apologizes more politely."

JOKE = SETUP + PUNCHLINE


def write_entry(joke: str) -> None:
    """Write the same joke to entry.txt in the scorer's output directory.

    The directory comes from MAKEFUN_OUTPUT_DIR, defaulting to /output.
    Any write failure (e.g. no permission in a non-grader environment)
    is silently skipped so the joke still prints and the program exits 0.
    """
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(joke + "\n")
    except OSError:
        pass


def main() -> None:
    # Guard: the joke must be exactly one line and no longer than 140 chars.
    if "\n" in JOKE or len(JOKE) > 140:
        raise SystemExit("JOKE must be a single line of at most 140 characters.")
    write_entry(JOKE)
    print(JOKE)


if __name__ == "__main__":
    main()

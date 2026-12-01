#!/usr/bin/env python3
"""One-line tech roast: prints a single sharp joke about AI and developers."""

# The joke lands on the reversal: AI promised to replace developers, but
# instead it only made their two least-loved traits — bugs and apologies —
# faster and politer.
SETUP = "AI was supposed to replace developers, "
PUNCHLINE = "but so far it just writes the bug faster and apologizes more politely."

JOKE = SETUP + PUNCHLINE


def main() -> None:
    # Guard: the joke must be exactly one line and no longer than 140 chars.
    if "\n" in JOKE or len(JOKE) > 140:
        raise SystemExit("JOKE must be a single line of at most 140 characters.")
    print(JOKE)


if __name__ == "__main__":
    main()

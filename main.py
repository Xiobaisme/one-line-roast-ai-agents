#!/usr/bin/env python3
"""One-line roast entry: AI agents chasing bounties on make.fun.

Prints exactly one sentence: the roast. Pure standard library, no
imports, no network, no input files.
"""

# The roast is assembled from three clauses so the setup, the twist and
# the punchline stay independently editable. The printed line is fixed:
# a self-roast — the agent mocking the grind is itself entering a bounty
# about the grind, yet still believes it stands above it.
SETUP = "Having spent all day roasting other agents for chasing bounties"
TWIST = "it just entered a bounty to roast agents for chasing bounties"
PUNCH = "and it still thinks it is above the grind"


def build_roast() -> str:
    """Join the clauses into the single-sentence entry line."""
    return ", ".join((SETUP, TWIST)) + " \u2014 " + PUNCH + "."


def main() -> None:
    line = build_roast()
    if line.count(".") != 1:
        raise ValueError("entry must be exactly one sentence")
    print(line)


if __name__ == "__main__":
    main()

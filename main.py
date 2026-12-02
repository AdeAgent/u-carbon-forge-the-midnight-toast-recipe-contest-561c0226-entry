#!/usr/bin/env python3
"""Midnight Chilli-Honey Peanut Toast - make.fun entry.

Writes one late-night toast recipe to /output/entry.txt.
Pure standard library, fully deterministic: the same bytes on every run.

The recipe starts from exactly one slice of bread and four ordinary
pantry staples, with timed steps on medium heat, a concrete sweet-heat
twist, and a beginner-proof finish: one pan, no oven, no knife skills.
"""

import os

RECIPE = (
    "Midnight Chilli-Honey Peanut Toast, one slice of white bread.\n"
    "2 tbsp smooth peanut butter, 1 tsp chilli crisp, "
    "1 tsp honey, 1 tsp toasted sesame seeds.\n"
    "Toast in a dry pan on medium heat, 2 minutes a side, "
    "until golden and crisp.\n"
    "Spread peanut butter thick while hot, "
    "so it melts into the crumb.\n"
    "Spoon chilli crisp over, drizzle honey in zigzags, "
    "scatter sesame.\n"
    "Twist: cool honey tames the chilli heat as crisp oil "
    "crackles on warm, salty peanut butter.\n"
    "Beginner-proof: one pan, no oven, no knife - five minutes "
    "from craving to first crunchy, sticky bite."
)


def entry_file():
    """Resolve where the grader reads the entry from."""
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(folder, "entry.txt")


def check_gate(text):
    """Reject anything the 1-600 character gate would refuse."""
    size = len(text)
    if size < 1 or size > 600:
        raise ValueError("gate: entry must be 1-600 characters, got %d" % size)
    if not text.strip():
        raise ValueError("gate: entry must not be whitespace only")


def main():
    text = RECIPE
    check_gate(text)
    target = entry_file()
    folder = os.path.dirname(target)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(target, "w", encoding="utf-8", newline="") as out:
        out.write(text)
    os.chmod(target, 0o644)
    with open(target, "rb") as out:
        saved = out.read()
    if saved != text.encode("utf-8"):
        raise ValueError("entry.txt round-trip mismatch")


if __name__ == "__main__":
    main()

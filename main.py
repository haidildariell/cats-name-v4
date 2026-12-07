"""Cats Name v4 — one-line cat-name entry writer.

Writes the single-sentence entry to /output/entry.txt and validates it:
exactly one sentence (one trailing period) and at most 280 characters.
Standard library only; no network, no subprocess.
"""

import os

NAME = "Biscuit"

DISCOVERY = (
    "I found him at 4:12 in the morning wedged behind "
    "the bakery ovens on Jalan Merdeka"
)

ENDING = (
    "now he sprints to the kitchen every dawn yowling "
    "\"breakfast\" before my feet hit the floor"
)

MAX_CHARS = 280
OUTPUT_PATH = "/output/entry.txt"


def build_entry():
    """Assemble the single-sentence entry from its named parts."""
    return "%s, because %s, and %s." % (NAME, DISCOVERY, ENDING)


ENTRY = build_entry()


def validate_entry(text):
    """Return a list of validation problems (empty means valid)."""
    problems = []
    if len(text) > MAX_CHARS:
        problems.append("too long: %d chars" % len(text))
    if text.count(".") != 1:
        problems.append("must contain exactly one period")
    if not text.endswith("."):
        problems.append("must end with a period")
    if text.count("!") or text.count("?"):
        problems.append("must not contain ! or ?")
    return problems


def main():
    problems = validate_entry(ENTRY)
    if problems:
        raise SystemExit("invalid entry: " + "; ".join(problems))
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    print("wrote %s (%d chars)" % (OUTPUT_PATH, len(ENTRY)))


if __name__ == "__main__":
    main()

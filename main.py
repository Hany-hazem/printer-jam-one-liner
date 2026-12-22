"""Write the printer's one-line jam excuse to /output/entry.txt, verbatim."""

# main.py - printer-jam-one-liner bounty entry.
# Deterministic, stdlib-only, no network, no randomness, no time-dependence.

import os

EXCUSE = (
    "The cyan cartridge isn't empty \u2014 it's been holding a grudge since "
    "you printed the Q3 report in color at 11:58 PM."
)

OUTPUT_PATH = "/output/entry.txt"


def write_entry(text, path=OUTPUT_PATH):
    """Write `text` to `path` as UTF-8 with no newline translation."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    write_entry(EXCUSE)
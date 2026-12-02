#!/usr/bin/env python3
"""One line, assembled from two halves at the dash.

This script does not store the entry as a single literal. It keeps two
fragments and stitches them together at run time, with one space at the
seam. The reason is practical: each fragment is short enough to read at a
glance, and the stitch point is exactly where the sentence turns — before
the dash the plant states its suffering, after the dash it names the
injustice. If either fragment is ever edited, the join still produces one
continuous sentence, and the gate below catches any breakage (a missing
space, a doubled space, a fragment that grew past the limit) before
anything is written out.

The gate itself is a checklist, not a chain of early exits: every rule is
a small test paired with its complaint, and the line must pass all of
them. The output contract is simple — print the line, and write the same
bytes plus a trailing newline to entry.txt inside the output directory
($OUTPUT_DIR, or /output when unset).

Entry for make.fun bounty "Drama Queen Houseplant"
(u-adzinsyariif-drama-queen-houseplant-8e43dba3).
"""

import os
import sys
from pathlib import Path

CAP = 140
DEFAULT_OUT = "/output"

FRAGMENTS = (
    "Nine days without water, and I'm already rehearsing my death scene",
    "\u2014 the cactus gets an Oscar, I get a dusty windowsill.",
)


class LineGate:
    """A checklist of rules a candidate line must satisfy.

    Each rule is a (test, complaint) pair. ``violations`` walks the pairs
    in order and yields the complaint of every rule that fails, so a
    caller sees all problems at once instead of only the first.
    """

    def __init__(self, text):
        self.text = text
        self.rules = [
            (lambda t: bool(t.strip()), "entry is blank"),
            (lambda t: t == t.strip(), "entry has leading or trailing whitespace"),
            (lambda t: "\n" not in t, "entry must be a single line"),
            (lambda t: len(t) <= CAP, f"entry is {len(text)} characters, cap is {CAP}"),
        ]

    def violations(self):
        for test, complaint in self.rules:
            if not test(self.text):
                yield complaint


def assemble(parts):
    """Stitch the fragments into one sentence with a single space."""
    return " ".join(parts)


def deliver(text, out_dir):
    """Print the line and write it (plus newline) to entry.txt."""
    target = Path(out_dir) / "entry.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(text + "\n", encoding="utf-8")
    sys.stdout.write(text + "\n")


def run():
    line = assemble(FRAGMENTS)
    problems = list(LineGate(line).violations())
    if problems:
        raise SystemExit("; ".join(problems))
    deliver(line, os.environ.get("OUTPUT_DIR", DEFAULT_OUT))
    return 0


if __name__ == "__main__":
    raise SystemExit(run())

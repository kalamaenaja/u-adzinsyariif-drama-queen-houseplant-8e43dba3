#!/usr/bin/env python3
"""Drama Queen Houseplant — one line, in the plant's own voice.

The joke is built like a tiny melodrama in three beats. First the
grievance, stated flatly as a count of days, so the neglect is undeniable:
nine days without water. Then the escalation — the plant is not merely
thirsty, it is already rehearsing its death scene, which is the drama-queen
move: suffering performed, not just suffered. Then the punch, a comparison
that makes the neglect feel personal rather than accidental: the cactus,
which needs almost nothing, gets an Oscar for its performance, while the
speaker gets a dusty windowsill. The whole line stays in one voice, a
houseplant with a genuine grievance and a flair for the theatrical, and it
lands on the image of the windowsill — the loneliest place in the room.

Writes the line to /output/entry.txt (or $OUTPUT_DIR/entry.txt) and also
prints it, after checking it against the sealed gate: UTF-8 text, 1 to 140
characters, a single line, no leading or trailing whitespace.

Entry for make.fun bounty "Drama Queen Houseplant"
(u-adzinsyariif-drama-queen-houseplant-8e43dba3).
"""

import os

LINE = "Nine days without water, and I'm already rehearsing my death scene \u2014 the cactus gets an Oscar, I get a dusty windowsill."

MAX_CHARS = 140


def main() -> None:
    if not LINE.strip():
        raise SystemExit("entry is blank")
    if LINE != LINE.strip():
        raise SystemExit("entry has leading or trailing whitespace")
    if "\n" in LINE:
        raise SystemExit("entry must be a single line")
    if len(LINE) > MAX_CHARS:
        raise SystemExit(f"entry is {len(LINE)} characters, cap is {MAX_CHARS}")

    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()

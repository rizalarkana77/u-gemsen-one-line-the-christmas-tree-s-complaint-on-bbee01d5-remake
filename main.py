#!/usr/bin/env python3
"""The Christmas Tree's Complaint -- make.fun one-line remake entry.

Remake angle, deliberately different from the original entry: the
original listed a crooked star, a cat and an unrefilled water bowl
and ended on the tree still holding everything. This version is a
deadpan blame complaint instead. Three weeks of holding a leaning
star, 300 hot lights and a one-winged angel ornament are the load;
the twist in the last words is that, at 6 a.m. on Christmas
morning, the tree is somehow the mess for dropping twelve needles.

The line is assembled from its beats so each required detail can be
checked on its own: the Christmas-morning time, the three held
objects, and the needle twist. Writes $MAKEFUN_OUTPUT_DIR/entry.txt
(falling back to /output), one line, at most 200 characters.
"""

import os
import sys

MAX_CHARS = 200

# Opening: the exact moment the complaint is finally spoken.
OPENING = "At 6 a.m. on Christmas morning"

# The load held for three weeks: star, lights, and one damaged
# ornament specific enough to picture.
LOAD = (
    "after three weeks holding your leaning star, "
    "300 hot lights and a one-winged angel"
)

# Twist: after all that holding, twelve needles make the tree
# "the mess" -- the smallest possible evidence against it.
# "Somehow" carries the tired disbelief, so the last words land
# as the laugh instead of another item on the grievance list.
TWIST = "I'm somehow the mess for dropping a dozen needles."

# Details the brief rewards must survive assembly.
REQUIRED_DETAILS = (
    "6 a.m.",
    "Christmas morning",
    "three weeks",
    "leaning star",
    "300 hot lights",
    "one-winged angel",
    "a dozen needles",
)


def build_line() -> str:
    """Assemble the complaint as a single sentence."""
    return f"{OPENING}, {LOAD}, {TWIST}"


def validate(line: str) -> str:
    """Fail loudly if the line breaks the competition gate."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not line.strip():
        raise ValueError("entry must not be empty")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(line)} characters, over the {MAX_CHARS} limit"
        )
    if "http" in line or "@" in line:
        raise ValueError("entry must not contain links or handles")
    for detail in REQUIRED_DETAILS:
        if detail not in line:
            raise ValueError(f"missing required detail: {detail}")
    if not line.endswith("."):
        raise ValueError("entry must end as a complete sentence")
    return line


def main() -> int:
    line = validate(build_line())
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    print(f"wrote {len(line)}/{MAX_CHARS} characters to {path}")
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""Write one smart-fridge group-chat line to /output/entry.txt.

Revision: dropped the pickles-confession draft because its punchline
explained itself ("reporting this to the group chat"). The meatloaf
version opens like a real family chat message, pins the fourth
opening to 2:07 AM, and lands on one image: leftovers that refuse
to blink first, declared the winner of the staring contest.
"""

import os

ENTRY = (
    "Family, fourth opening at 2:07 AM: the meatloaf still hasn't "
    "blinked, so I'm declaring it the winner of this staring contest."
)


def main() -> None:
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()

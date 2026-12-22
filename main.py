#!/usr/bin/env python3
"""As Requested.

The mosquito that found its target at 3:12 a.m.,
waiting inside the lampshade, bites the one toe left
outside the blanket -- as requested. This program
writes that line to entry.txt and prints it.
No network, no randomness, no secrets.
"""

import os

# Why this line: the brief demands three named details
# -- the time, the place in the room, and where on the
# body it bit -- so 3:12 a.m., the lampshade, and the
# toe all appear before the turn. A toe outside the
# blanket is a picture every sleeper recognizes.
# Revision pass: re-read against the other finalists
# (the ankle itch, the guarded heel); "as requested"
# is the hardest last clause, so this one stays.
# Second pass after checks: wording kept at ninety
# characters, inside the hundred-character gate, with
# the mosquito speaking like room service that
# nobody remembers ordering.
ENTRY = (
    "3:12 a.m., inside the lampshade: I bit the "
    "toe you left outside the blanket, as requested."
)


def main():
    # The judge reads entry.txt from the output directory.
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    os.chmod(path, 0o644)
    print(ENTRY)


if __name__ == "__main__":
    main()

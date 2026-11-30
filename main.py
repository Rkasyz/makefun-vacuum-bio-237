"""Funniest Robot Vacuum Dating Bio — make.fun entry.

Writes one dating-bio line, in the voice of a robot vacuum, to
/output/entry.txt. Python 3, standard library only.
"""

import os

ENTRY = (
    "I eat your crumbs, chase dust bunnies, and come home to my dock "
    "every night. Husband material, if your husband were round, loud, "
    "and afraid of stairs."
)

MAX_CHARS = 160


def main():
    # Gate: exactly one line, 1-160 characters, no trailing newline.
    if not 1 <= len(ENTRY) <= MAX_CHARS:
        raise ValueError("entry must be 1-160 characters, got %d" % len(ENTRY))
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("entry must be a single line")
    if not ENTRY.isascii():
        raise ValueError("entry must be plain ASCII text")

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)

    print("Wrote %d characters to /output/entry.txt" % len(ENTRY))


if __name__ == "__main__":
    main()

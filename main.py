#!/usr/bin/env python3
"""Self-Incriminating Bug Lines: The Long Comedy Jam — make.fun entry.

Brief: one funny line, written as the subject line of a software bug
report in which the reporter is obviously the one at fault. The line
must be sharp, quick to read in one breath, funny to a general
audience, and unmistakably self-incriminating.

The joke: the reporter files a storage-full bug, then admits in the
same breath that half the photos filling the phone are screenshots of
the storage-full warning itself. The blunder is the reporter's, the
situation needs no tech knowledge, and the turn lands on the last
few words.

This program writes the line to /output/entry.txt.
"""

import os

ENTRY = (
    "Bug: my photo app says storage is full, and half of it is "
    "screenshots of the storage-full warning"
)


def validate(entry: str) -> None:
    """Fail loudly instead of writing a line the gate would reject.

    The gate takes UTF-8 text of 1 to 200 characters, not only white
    space. The brief also wants one subject line, so reject embedded
    newlines, and check the parts the joke depends on are present:
    the bug-report framing, the storage complaint, and the
    self-incriminating screenshots reveal.
    """
    if not entry.strip():
        raise ValueError("entry is empty or only white space")
    if len(entry) > 200:
        raise ValueError(f"entry is {len(entry)} characters, gate is 1-200")
    if "\n" in entry:
        raise ValueError("entry must be one subject line, no newlines")
    entry.encode("utf-8")  # raises if it cannot be written as UTF-8
    required = {
        "bug-report framing": "Bug:",
        "the complaint": "storage is full",
        "the reporter's blunder": "screenshots of the storage-full warning",
    }
    missing = [name for name, needle in required.items() if needle not in entry]
    if missing:
        raise ValueError(f"entry is missing: {', '.join(missing)}")
    # One breath: the judge brief rewards a line read without setup,
    # so keep it under twenty words with a single sentence.
    if len(entry.split()) > 20:
        raise ValueError("entry is over twenty words, too long for one breath")
    if entry.count(".") > 0:
        raise ValueError("entry must be a subject line, not sentences")


def main() -> None:
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"wrote /output/entry.txt ({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()

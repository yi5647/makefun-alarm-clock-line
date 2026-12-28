"""One line you say to your alarm clock.

Writes one line to /output/entry.txt: a half-asleep
bargain promising five more minutes will somehow
produce a bed-making morning person by seven.
"""
import os

ENTRY = (
    "Five more minutes and I swear I'll get up, make "
    "the bed, and become the person you keep introducing "
    "me to at 7 a.m."
)
MAX_CHARS = 160  # gate: 1-160 characters, one line


def main() -> None:
    if not 1 <= len(ENTRY) <= MAX_CHARS:
        raise ValueError("entry length out of range")
    if "\n" in ENTRY:
        raise ValueError("entry must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"wrote /output/entry.txt ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()

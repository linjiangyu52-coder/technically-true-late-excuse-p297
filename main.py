"""One technically true excuse for being late.

The joke rests on a plain literal fact: a wedding party is a single
party (one group, one noun), however many people walk through the
door you are holding. Holding a door for one party can therefore
really take as long as forty people need to pass, which is exactly
the sort of delay a person can report at the door with a straight
face. Nothing in the line needs traffic, an alarm, or a lie.
"""

import os

LINE = (
    "Sorry I'm late: I held the door for one party — a wedding party, "
    "technically one party, all forty of them."
)

MAX_CHARS = 180


def check(line: str) -> str:
    """Enforce the competition gate before anything is written."""
    if not line.strip():
        raise ValueError("entry must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} characters, over {MAX_CHARS}")
    return line


def main() -> None:
    line = check(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    print(line)
    print(f"{len(line)} characters, within the {MAX_CHARS} limit")


if __name__ == "__main__":
    main()

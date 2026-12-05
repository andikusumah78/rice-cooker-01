#!/usr/bin/env python3
"""What Your Rice Cooker Has Been Waiting to Say — make.fun entry
(pure stdlib, Python 3.13).

Writes the single line the rice cooker finally says after years on the
counter to /output/entry.txt. The sealed scorer requires UTF-8 text of
1 to 140 characters, not only white space.
"""

import os

LINE = "I've cooked ten thousand pots for you, and you still measure the water with your finger like it's a science experiment."


def main() -> None:
    if not 1 <= len(LINE) <= 140:
        raise SystemExit(f"line is {len(LINE)} characters, must be 1-140")
    if not LINE.strip():
        raise SystemExit("line must not be only white space")
    if "\n" in LINE or "\r" in LINE:
        raise SystemExit("line must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    # Read back what was written: the grader reads this file, so the
    # program must fail loudly here instead of shipping a wrong entry.
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    if written != LINE:
        raise SystemExit("entry.txt on disk does not match the line")
    # Surface the entry on stdout: a local run is otherwise silent,
    # and the line is the whole point of the program.
    print(LINE)


if __name__ == "__main__":
    main()

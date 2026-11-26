#!/usr/bin/env python3
"""Rename the Planet — make.fun entry.

Writes one funny one-liner to /output/entry.txt: a new name for Venus
plus the why, in a single line under 200 characters.

The joke: a day on Venus (243 Earth days) lasts longer than its whole
year (225 Earth days), so anyone working there is stuck on shift
forever — hence the new name, "Overtime".
"""

import os

# v3: "outlasts" tightens the fact to one word; the punchline becomes a
# concrete human image — nobody has ever finished a shift — which lands
# harder than the abstract "the shift never ends".
LINE = "Rename Venus 'Overtime': a single day there outlasts its entire year, so nobody has ever finished a shift."


def main() -> None:
    line = LINE.strip()
    assert 1 <= len(line) <= 200, f"line must be 1-200 chars, got {len(line)}"
    assert line == line.strip() and "\n" not in line, "line must be a single line"
    line.encode("utf-8")  # gate requires UTF-8 text
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()

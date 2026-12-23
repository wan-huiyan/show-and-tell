#!/usr/bin/env python3
"""A skill's frontmatter description may be at most 1,024 characters.

Exit 0 = within the limit, 1 = too long, 3 = could not check (no description found).
"""
import pathlib
import re
import sys

LIMIT = 1024


def main():
    try:
        text = (pathlib.Path(__file__).resolve().parent.parent / "SKILL.md").read_text(encoding="utf-8")
    except OSError as error:
        print(f"could not check: {error}")
        return 3
    front = re.search(r"\A---\n(.*?)\n---", text, re.S)
    # A folded block (`description: >`): the indented lines under the key, joined by spaces.
    block = front and re.search(r"^description: >-?\n((?:  .*\n?)+)", front.group(1) + "\n", re.M)
    if not block:
        print("could not check: no folded `description:` block in SKILL.md")
        return 3
    length = len(" ".join(line.strip() for line in block.group(1).splitlines()))
    print(f"description: {length} characters (limit {LIMIT})")
    return 0 if 0 < length <= LIMIT else 1


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""Midnight Honey-Butter Cinnamon Toast.

Entry for make.fun's The Midnight Toast Recipe Contest
(u-carbon-forge-the-midnight-toast-recipe-contest-561c0226).

The program writes one short toast recipe to /output/entry.txt:
one slice of bread, four ordinary pantry ingredients, steps a
first-time cook can follow in four minutes at 3 a.m.

Run:  python3 main.py
The output directory is /output by default; set the
MAKEFUN_OUTPUT_DIR environment variable to write elsewhere.
"""

import os
import sys

RECIPE = """Midnight Honey-Butter Cinnamon Toast

One thick slice of white bread, plus four pantry friends: butter, honey, cinnamon, and a pinch of salt.

1. Toast the bread until golden at the edges and still soft in the middle.
2. Butter it straight off the heat, so it melts into every crumb.
3. Drizzle honey in slow zigzags so it pools in the warm crumb, then dust with cinnamon and the tiniest pinch of salt.
4. Eat it warm, over the sink, in the quiet dark.

Sweet, salty, warm and buttery -- the 3 a.m. hug you can make in four minutes, with no pan and no fuss."""

MIN_CHARS = 1
MAX_CHARS = 600


def main() -> int:
    text = RECIPE.strip() + "\n"

    # The contest gate: 1 to 600 characters of UTF-8 text, not only whitespace.
    if not MIN_CHARS <= len(text.strip()) <= MAX_CHARS:
        print(
            f"error: recipe is {len(text.strip())} characters, "
            f"must be {MIN_CHARS}-{MAX_CHARS}",
            file=sys.stderr,
        )
        return 1
    try:
        text.encode("ascii")
    except UnicodeEncodeError:
        print("error: recipe must be plain ASCII", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)

    print(f"wrote {out_path} ({len(text.strip())} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

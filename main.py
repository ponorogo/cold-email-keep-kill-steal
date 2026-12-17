#!/usr/bin/env python3
"""Write the cold-email subject line formula entry to /output/entry.txt.

Why it works: an exact artifact plus a telltale detail only someone
who actually looked would know ("Pro dead-center") proves the email
is not a mass blast. "Keep, kill, or steal" turns the reply into a
one-word decision instead of homework, and "steal" promises a
paste-ready one-line fix inside, so opening the email feels like
collecting something rather than granting a favour.
"""

import os
import sys

ENTRY = """Formula: "[Exact artifact + telltale detail]: keep, kill, or steal this [one-line fix they can paste]?"
Example: "Your pricing page's 3-plan table, Pro dead-center: keep, kill, or steal this paste-ready anchor line under Pro?"
"""


def main() -> int:
    words = ENTRY.split()
    if len(words) >= 40:
        print(f"Entry is {len(words)} words; must stay under 40.", file=sys.stderr)
        return 1
    if ENTRY.count("keep, kill, or steal") != 2:
        print("Formula and example must both carry 'keep, kill, or steal'.",
              file=sys.stderr)
        return 1

    out_path = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)

    print(ENTRY, end="")
    print(f"[{len(words)} words -> {out_path}]")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

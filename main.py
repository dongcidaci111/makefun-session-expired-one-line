#!/usr/bin/env python3
"""One-line session-expired notice for the make.fun bounty."""

LINE = "Your session expired 40 minutes ago; everything since was unsaved, so please log in again and rewrite it like you meant it the first time."

import os


def main():
    # The bounty asks for exactly one line, at most 199 characters:
    # the session-expired notice, as funny and as painful as possible.
    # The sting is the delay: it expired long before it told you.
    assert "\n" not in LINE and len(LINE) <= 199
    print(LINE)
    # Judges read /output/entry.txt; locally MAKEFUN_OUTPUT_DIR points there.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

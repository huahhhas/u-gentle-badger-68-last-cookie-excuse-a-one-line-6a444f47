#!/usr/bin/env python3
"""Last Cookie Excuse: writes one funny excuse line to /output/entry.txt."""
import os

LINE = 'I was saving it for later, but later showed up early — wearing my face and holding a glass of milk.'

def main():
    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()

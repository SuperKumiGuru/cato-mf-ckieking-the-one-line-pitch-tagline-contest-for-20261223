#!/usr/bin/env python3
# One-Line Pitch tagline entry for the make.fun bounty contest.
"""Write the tagline to /output/entry.txt."""

import os

TAGLINE = "Your code compiles — your bounty follows."

def main():
    output_dir = "/output"
    output_path = os.path.join(output_dir, "entry.txt")
    os.makedirs(output_dir, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(TAGLINE + "\n")

if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""The internet in one word.

Entry: a program that writes one text to /output/entry.txt: the internet
in one word.
"""
import os

JOKE = "Doomscrolling."

# The entry must be exactly one word.
assert "\n" not in JOKE, "JOKE must be a single line"
assert len(JOKE.rstrip(".").split()) == 1, "JOKE must be one word"

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE + "\n")

if __name__ == "__main__":
    main()

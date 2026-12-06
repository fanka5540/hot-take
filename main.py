"""Contest entry for "Hot Take".

One controversial but true take on AI coding agents, 1 to 199 characters,
stated as a single sentence with no hedging: tireless interns, confidence, no memory.
Writes the entry line to /output/entry.txt (UTF-8, newline-terminated).
"""

import os

LINE = "AI coding agents are just interns with infinite confidence and no memory: the code compiles, the tests pass, and you are still the one who gets paged at 2 a.m."
OUTPUT_PATH = "/output/entry.txt"


def write_entry(path, text):
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")


def main():
    write_entry(OUTPUT_PATH, LINE)


if __name__ == "__main__":
    main()

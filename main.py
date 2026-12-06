"""The Worst Sentence in a Code Review -- entry program.

Writes the single chosen sentence to /output/entry.txt.
Standard library only, deterministic, no network.
"""

import os

ENTRY = "Your variable is named data2 and now I have to approve a diff where nobody, including you, knows what data was."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

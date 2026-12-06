"""The Worst Sentence in a Code Review -- entry program.

Writes the single chosen sentence to /output/entry.txt.
Standard library only, deterministic, no network.
"""

import os

ENTRY = "Your variable is named data2 and now I have to approve a diff where nobody, including you, knows what data was."

MAX_CHARS = 280


def validate(text):
    """Check the entry against the competition gate before writing."""
    stripped = text.strip()
    if not stripped:
        raise ValueError("entry must not be blank")
    if len(stripped) != len(text):
        raise ValueError("entry must not have leading or trailing whitespace")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError("entry exceeds %d characters" % MAX_CHARS)
    return text


def main():
    text = validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print("wrote /output/entry.txt (%d chars)" % len(text))


if __name__ == "__main__":
    main()

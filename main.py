"""Your Cat's One-Line Review of Your Life Choices.

Writes the cat's one-line review of its human's life choices to
/output/entry.txt. Standard library only, no network, no input files.
The line is a constant written by hand: 99 characters, inside the
1-199 character gate.
"""

import os

# The review, in the cat's own voice. Career, hours, money and
# relationships all go through feline judgment; the verdict is the
# food budget, and the love life is not even worth staying awake for.
LINE = (
    "Fourteen hours at a job you hate, a salary that buys the cheap "
    "food, and a love life I nap through."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 199


def main() -> None:
    if not 1 <= len(LINE) <= MAX_CHARS:
        raise ValueError(
            "entry must be 1-%d characters, got %d" % (MAX_CHARS, len(LINE))
        )
    if not LINE.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("entry must be a single line")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)
    print("wrote %d characters to %s" % (len(LINE), OUTPUT_PATH))


if __name__ == "__main__":
    main()

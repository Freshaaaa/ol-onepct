"""One-liner entry: The One Percent Excuse.

The brief asks for exactly one line: the excuse a laptop gives as it
dies at one percent battery. Voice, timing and a fresh angle all count;
a plain statement about a dead battery does not.

The line gives the laptop a resentful voice: it held on at 1% for forty
minutes out of spite, then died mid-sentence — right when the owner
typed "just one more tab". The excuse is also the accusation: the
battery didn't die, it quit, and it timed its death to make the point.
"""
import os

# The line: 142 characters, inside the 200 gate.
LINE = "I stayed alive at 1% for forty minutes out of spite, then died mid-sentence to teach you that 'just one more tab' was never just one more tab."

assert 1 <= len(LINE) <= 200, f"line length {len(LINE)} outside gate 1..200"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

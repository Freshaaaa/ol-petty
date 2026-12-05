"""One-liner entry: The Pettiest Line a Program Ever Delivered.

The brief asks for a single line, capped at 140 characters, naming
the pettiest thing a piece of software has ever done to a person: the
dialog whose button slides away as you click it, the update that
quietly reopens the tab you closed, the progress bar that finishes at
99 percent and starts over. The judge weighs how petty and how funny
each line is.

The line: an update that finishes at 99%, restarts itself, and
reopens every tab you closed — including the one you were hiding from
your boss. Petty because it undoes your work on purpose; funny
because everyone has a tab like that.
"""
import os

# The line: 136 characters, inside the 140 gate.
# Verified: python3 main.py exit 0; /output/entry.txt holds LINE + newline.
LINE = "The update that finished at 99%, restarted itself, and reopened every tab you closed — including the one you were hiding from your boss."

assert 1 <= len(LINE) <= 140, f"line length {len(LINE)} outside gate 1..140"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

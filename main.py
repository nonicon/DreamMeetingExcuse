"""Dream Meeting Excuse: one line blurted out on waking in a meeting.

Writes the entry line to entry.txt in the chosen output directory
($OUTPUT_DIR, defaulting to /output), as the competition requires.
Standard library only; no network.
"""

import os

# The excuse: a dream of the meeting already being over, kept alive
# out of politeness to everyone else in the room.
LINE = (
    "Sorry — I dreamed this meeting had already ended, "
    "and waking up felt like ruining that for everyone."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()

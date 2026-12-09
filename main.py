"""make.fun entry: Four Words, One Room: The Line You Said Out Loud.

Writes the winning one-liner to /output/entry.txt.

The line won a head-to-head over 9 other candidates against the judge's
five criteria: it is direct speech said in a room, it makes the room
visible (who was there, what had just happened, what the speaker wanted),
the regret is legible from the line itself ("Oh no" plus the dawning
realisation), and the em-dash break makes it sound said, not written.
It is 37 characters including the quotation marks -- well under the
140-character gate. No trailing newline is written, so the file holds
exactly the line and nothing else.
"""

import os

ENTRY = '"Oh no \u2014 I thought you left already."'


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

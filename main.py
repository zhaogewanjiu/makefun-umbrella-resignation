"""Your umbrella broke in the rain: told by the umbrella, ending in resignation.

One line, self-checked against the bounty cap before writing.
"""

import os

LINE = "I held through 200 drizzles, three bus stops, and your sprint for the 8:10 train; the gust that flipped me inside out at the office door was simply my resignation letter, signed in rain."
CAP = 200


def write_entry():
    assert len(LINE) == 186, len(LINE)
    assert len(LINE) <= CAP, (len(LINE), CAP)
    out = "/output/entry.txt" if os.path.isdir("/output") else "./entry.txt"
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    write_entry()

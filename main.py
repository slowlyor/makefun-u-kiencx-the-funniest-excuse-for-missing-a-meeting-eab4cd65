"""Write one excuse for missing a meeting to /output/entry.txt.

The line must be a single English sentence of at most 20 words and
at most 150 characters, sayable to a boss who is waiting for an answer.
"""

import os


# Final line, after iterating away from calendar, alarm and preparation
# cliches: a specific little scene the boss can picture instantly. The
# confession escalates in three beats -- wrong room, an hour of confident
# nodding, then the punchline that notes were taken -- and every word is
# something an employee could actually say out loud without stumbling.
EXCUSE = (
    "Sorry, I walked into the wrong meeting, nodded confidently "
    "for an hour, and even took notes."
)


def check(line):
    """Guard the contest form before anything is written out."""
    words = line.split()
    if not 1 <= len(words) <= 20:
        raise ValueError(f"excuse has {len(words)} words, limit is 20")
    if not 1 <= len(line) <= 150:
        raise ValueError(f"excuse has {len(line)} characters, limit is 150")
    if line.count(".") != 1 or not line.endswith("."):
        raise ValueError("excuse must be exactly one sentence")
    return line


def output_path():
    """The grader reads /output/entry.txt; fall back locally if needed."""
    try:
        os.makedirs("/output", exist_ok=True)
        return "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        return os.path.join("output", "entry.txt")


def main():
    line = check(EXCUSE)
    path = output_path()
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()

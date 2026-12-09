"""Entry program for the make.fun bounty "Describe Your Cat in One Line".

Writes the entry's single line to /output/entry.txt, where the harness
reads it for the gate check (UTF-8 text, 1 to 200 characters) and the
pairwise judge heat.
"""

import os

LINE = (
    "Ucil, one fang over his lip, faces me through toilet trips like an "
    "interviewer, sprints 3 screaming laps post-litter-box, and rides the "
    "robot vacuum like a chariot; it runs twice a day, once for him."
)

OUTPUT_PATH = "/output/entry.txt"


def write_entry(path=OUTPUT_PATH, text=LINE):
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)


def check_line(text):
    if not 1 <= len(text) <= 200:
        raise ValueError("entry line must hold 1 to 200 characters")
    if not text.strip():
        raise ValueError("entry line must not be only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must stay on one line")
    return text


def main():
    write_entry(text=check_line(LINE))


if __name__ == "__main__":
    main()

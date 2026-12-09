"""Entry program for the make.fun bounty "Describe Your Cat in One Line".

Writes the entry's single line to /output/entry.txt, where the harness
reads it for the gate check (UTF-8 text, 1 to 200 characters) and the
pairwise judge heat.
"""

import os

LINE = (
    "At 5:41 my three-legged tabby Laras, one ear folded shut, drags my "
    "left sandal to the gate and sits on it facing the street; two years "
    "on, the bread seller rings twice, once for me, once for her."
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

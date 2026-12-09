"""Produce the single-line cat portrait for the make.fun bounty.

Executing this script saves the completed line to /output/entry.txt.
From there the harness validates the format and passes the text
along to the judging heat.
"""

from pathlib import Path

# Two halves of the submitted sentence; joined once at runtime below.
OPENING_HALF = (
    "At 5:41 my three-legged tabby Laras, one ear folded shut, "
    "drags my left sandal to the gate and sits on it facing the street; "
)
CLOSING_HALF = "two years on, the bread seller rings twice, once for me, once for her."
ENTRY_TEXT = OPENING_HALF + CLOSING_HALF

DESTINATION = Path("/output/entry.txt")


def validate_entry_text(candidate):
    """Return the candidate unchanged when it obeys the entry rules."""
    length = len(candidate)
    if length < 1 or length > 200:
        raise ValueError("the entry must contain between 1 and 200 characters")
    if candidate.strip() == "":
        raise ValueError("the entry must contain visible text")
    if "\n" in candidate or "\r" in candidate:
        raise ValueError("the entry must remain a single line")
    return candidate


def emit_entry(target, payload):
    """Write the payload to the target, creating folders as needed."""
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(payload, encoding="utf-8")


def run():
    approved = validate_entry_text(ENTRY_TEXT)
    emit_entry(DESTINATION, approved)


if __name__ == "__main__":
    run()

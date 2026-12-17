#!/usr/bin/env python3
"""The Umbrella's Excuse: emits its vanishing defence."""
import os

EXCUSE = (
    "I did not vanish. I saw the rain, remembered I am a fabric roof "
    "with commitment issues, and chose the bus stop bench, where three "
    "other umbrellas are also pretending they do not know you."
)


def explain_absence() -> None:
    assert len(EXCUSE) <= 280  # gate: at most 280 characters
    shelter = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(shelter, exist_ok=True)
    note_path = os.path.join(shelter, "entry.txt")
    with open(note_path, "w", encoding="utf-8") as note:
        note.write(EXCUSE + "\n")


if __name__ == "__main__":
    explain_absence()

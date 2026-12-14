"""A tiny tardiness note, delivered by a punctual mind."""

import os
from pathlib import Path

APOLOGY = "I was on time in my head, but my body filed for an extension."


def destination_folder():
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR")
    return Path(chosen) if chosen else Path("/output")


def deliver_note():
    folder = destination_folder()
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(APOLOGY, encoding="utf-8")


if __name__ == "__main__":
    deliver_note()

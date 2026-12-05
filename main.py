"""Deliver this competition's single sales-pitch line.

PITCH below is the whole entry, kept as one fixed constant so no runtime
surprise can slip into it. A run drops it as entry.txt in the make.fun output
directory and echoes it to stdout, so the same script serves as the submission
and as a quick local check.
"""

import os
from pathlib import Path

PITCH = (
    "Scented candles, $5 each, fresh stock - for the skunk who wants, "
    "just once, to be the best smell in the room."
)

OUTPUT_DIR_ENV = "MAKEFUN_OUTPUT_DIR"
DEFAULT_OUTPUT_DIR = "/output"
ENTRY_FILENAME = "entry.txt"


def output_dir() -> Path:
    """Return the directory make.fun expects the entry in."""
    return Path(os.environ.get(OUTPUT_DIR_ENV, DEFAULT_OUTPUT_DIR))


def write_entry(directory: Path) -> Path:
    """Write the pitch, plus a final newline, and return the file's path."""
    directory.mkdir(parents=True, exist_ok=True)
    target = directory / ENTRY_FILENAME
    target.write_text(PITCH + "\n", encoding="utf-8")
    return target


def main() -> None:
    target = write_entry(output_dir())
    print(PITCH)
    print(f"-> written to {target} ({len(PITCH)} characters before the newline)")


if __name__ == "__main__":
    main()

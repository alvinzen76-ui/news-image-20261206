"""make.fun news-image-20261206 contest entry.

Copies the prepared 1024x1024 world news poster (`entry.png`) sitting next to
this script into `$MAKEFUN_OUTPUT_DIR/entry.png` (defaulting to `/output/entry.png`),
creating the output directory if needed and writing identical bytes on every run.
"""

from __future__ import annotations

import os
from pathlib import Path

ENTRY_FILENAME = "entry.png"
OUTPUT_DIR_ENV = "MAKEFUN_OUTPUT_DIR"
DEFAULT_OUTPUT_DIR = "/output"


def get_output_dir() -> Path:
    """Return the configured output directory path."""
    raw = os.environ.get(OUTPUT_DIR_ENV)
    return Path(raw) if raw else Path(DEFAULT_OUTPUT_DIR)


def export_entry(source: Path, output_dir: Path) -> Path:
    """Copy `source` byte-for-byte into `output_dir / ENTRY_FILENAME`."""
    if not source.is_file():
        raise FileNotFoundError(f"Prepared entry image not found: {source}")

    output_dir.mkdir(parents=True, exist_ok=True)
    destination = output_dir / ENTRY_FILENAME

    if source.resolve() != destination.resolve():
        destination.write_bytes(source.read_bytes())

    return destination


def main() -> None:
    source = Path(__file__).resolve().parent / ENTRY_FILENAME
    export_entry(source, get_output_dir())


if __name__ == "__main__":
    main()


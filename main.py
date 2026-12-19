#!/usr/bin/env python3
"""Your Pillow Texts You at Midnight entry.

Writes one short funny line to the output path: the midnight text
message from the pillow to the person sleeping on it.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "you cried on one side, drooled on the other, and rehearsed an "
    "apology into my corner tonight. pick one emotion per side."
)

MAX_CHARS = 140
DEFAULT_OUTPUT = "/output/entry.txt"


def validate_entry(text: str) -> None:
    """Raise ValueError if the entry breaks the contest gate."""
    if not text or not text.strip():
        raise ValueError("entry must be non-empty")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, limit is {MAX_CHARS}")
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if any(ord(char) < 32 or ord(char) == 127 for char in text):
        raise ValueError("entry must not contain control characters")
    if not text.endswith("."):
        raise ValueError(
            f"entry must end with a period, got {text[-1]!r} as last character"
        )
    if "  " in text or "\t" in text or "\u00a0" in text:
        raise ValueError("entry must use single ASCII spaces between words")
    if ".." in text:
        raise ValueError("entry must not contain consecutive periods")
    text.encode("utf-8")  # raises UnicodeEncodeError if not encodable


def resolve_output_path() -> Path:
    """Return ENTRY_OUTPUT if set, otherwise the default output path."""
    return Path(os.environ.get("ENTRY_OUTPUT") or DEFAULT_OUTPUT)


def write_entry(path: Path, text: str) -> None:
    """Write the entry as UTF-8, creating parent directories if needed."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def verify_written(path: Path, text: str) -> None:
    """Read the file back and confirm it matches byte-for-byte."""
    written = path.read_bytes()
    expected = text.encode("utf-8")
    if written != expected:
        raise ValueError(
            f"read-back mismatch: {len(written)} bytes on disk, "
            f"expected {len(expected)} bytes"
        )
    if written.decode("utf-8") != text:
        raise ValueError("read-back text does not match the entry")


def main() -> int:
    validate_entry(ENTRY)
    output_path = resolve_output_path()
    write_entry(output_path, ENTRY)
    verify_written(output_path, ENTRY)
    byte_count = len(ENTRY.encode("utf-8"))
    print(f"wrote {len(ENTRY)} chars ({byte_count} UTF-8 bytes) to {output_path}")
    print(f"verified read-back byte-for-byte: OK (limit {MAX_CHARS} chars)")
    print(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())

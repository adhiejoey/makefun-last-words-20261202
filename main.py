"""Copy the one-line last words in entry.txt to the output directory.

Stdlib only: the make.fun grading server runs Python 3.13 with no
third-party packages, so this module imports os, sys and pathlib only.
It reads entry.txt next to this file, checks the competition gate
(UTF-8, a single line, 1 to 199 characters, not only whitespace) and
writes the text byte-identical to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output). It never deletes or recreates the output directory;
it only creates it if missing (mkdir exist_ok) and writes the file.
"""

import os
import sys
from pathlib import Path

MAX_ENTRY_LENGTH = 199
MIN_ENTRY_LENGTH = 1


def validate_entry(text: str) -> str:
    """Return the entry text unchanged, or raise ValueError naming the gate it fails.

    The competition gate: one line, 1 to 199 UTF-8 characters, not only
    whitespace, no trailing newline.
    """
    if len(text) < MIN_ENTRY_LENGTH:
        raise ValueError(
            f"entry is empty: gate requires {MIN_ENTRY_LENGTH} to "
            f"{MAX_ENTRY_LENGTH} characters"
        )
    if len(text) > MAX_ENTRY_LENGTH:
        raise ValueError(
            f"entry is {len(text)} characters: gate caps entries at "
            f"{MAX_ENTRY_LENGTH} characters"
        )
    if not text.strip():
        raise ValueError("entry is only whitespace: gate requires non-blank text")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line with no newline characters")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    return text


def main() -> int:
    repo_root = Path(__file__).resolve().parent
    source = repo_root / "entry.txt"
    try:
        text = source.read_text(encoding="utf-8")
    except FileNotFoundError:
        print("error: entry.txt not found next to main.py", file=sys.stderr)
        return 1
    except UnicodeDecodeError:
        print("error: entry.txt is not valid UTF-8", file=sys.stderr)
        return 1

    try:
        text = validate_entry(text)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_bytes(text.encode("utf-8"))
    print(f"wrote entry.txt ({len(text)} characters) to {out_dir}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

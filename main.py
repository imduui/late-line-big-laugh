"""Late Line, Big Laugh — entry program.

Writes a single original one-line excuse for being late to work to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

Stdlib only. Validates the line before writing: it must be one line,
1-140 characters, valid UTF-8, and not only whitespace.
"""

import os
import sys
import unicodedata

ENTRY_LINE = (
    "Sorry I'm late \u2014 a goose claimed the bike lane this morning, "
    "and I'm not arguing with a goose before 9 a.m."
)

MAX_CHARS = 140


def validate(line: str) -> None:
    """Raise ValueError if the line breaks the competition gate."""
    if not isinstance(line, str):
        raise ValueError("entry must be text")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(line)} characters, over the {MAX_CHARS} limit"
        )
    # No control characters: a stray tab or bell would break the one-line gate.
    for ch in line:
        if unicodedata.category(ch) == "Cc":
            raise ValueError(
                f"entry contains a control character (U+{ord(ch):04X})"
            )
    # Valid UTF-8: encode strictly; a stray surrogate would raise here.
    line.encode("utf-8", errors="strict")


def main() -> int:
    validate(ENTRY_LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY_LINE + "\n")
    print(f"wrote {len(ENTRY_LINE)} chars to {path}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""Empty Mug, 3 PM: one text, at most 160 characters.

Writes the mug's text message to /output/entry.txt, as the competition
harness expects.

The joke, in one glance: by 3 PM everything else on the desk has been
topped up -- the laptop is charged, the plant is watered, the water
bottle has been refilled twice -- except the one thing on the desk
the owner actually drinks from. The mug has noticed, and it has
somehow found a phone.
"""

import os
import sys
import tempfile

# The entry text. Kept as a single literal so what ships is exactly
# what was proofread; the length is checked again at runtime below.
TEXT = (
    "3pm. Laptop's charged, plant's watered, your bottle's been "
    "refilled twice. I'm the only thing on this desk at 0% — "
    "and the only one you can drink from."
)

MAX_CHARS = 160
DEFAULT_OUTPUT = "/output/entry.txt"


def check(text: str) -> str:
    """Enforce the competition gate: UTF-8 text of 1..160 characters."""
    cleaned = text.strip()
    if not cleaned:
        raise ValueError("entry text is empty")
    if len(cleaned) > MAX_CHARS:
        raise ValueError(f"entry text is {len(cleaned)} chars, cap is {MAX_CHARS}")
    cleaned.encode("utf-8")  # raises if not encodable
    return cleaned


def write_atomically(path: str, text: str) -> None:
    """Write via a temp file in the same directory, then rename."""
    directory = os.path.dirname(os.path.abspath(path))
    os.makedirs(directory, exist_ok=True)
    fd, tmp = tempfile.mkstemp(dir=directory, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(text + "\n")
        os.replace(tmp, path)
    except BaseException:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise


def main(argv: list[str]) -> int:
    out = argv[1] if len(argv) > 1 else os.environ.get("ENTRY_OUTPUT", DEFAULT_OUTPUT)
    text = check(TEXT)
    write_atomically(out, text)
    print(f"wrote {len(text)}/{MAX_CHARS} chars to {out}")
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))

"""Empty Mug, 3 PM: write the mug's one text to /output/entry.txt.

The joke is told in a real texting voice: a small greeting, the 3 PM
timestamp that puts the mug on the desk, one concrete detail only an
empty mug would have (the coffee ring), a direct plea for the refill,
and the laugh saved for the last clause.
"""

import os

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 160

TEXT = (
    "hey, it's your mug. 3 PM and I'm down to a coffee ring and spite. "
    "refill me, or tomorrow's first sip is just yesterday introducing itself."
)


def validate(text: str) -> str:
    """Return the text unchanged, or fail loudly before writing anything."""
    if not text.strip():
        raise ValueError("the mug has nothing to say")
    if len(text) > MAX_CHARS:
        raise ValueError(f"text is {len(text)} chars, limit is {MAX_CHARS}")
    return text


def main() -> None:
    text = validate(TEXT)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(text + "\n")
    print(f"wrote {len(text)} chars to {OUTPUT_PATH}: {text}")


if __name__ == "__main__":
    main()

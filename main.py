"""Late-excuse one-liner: writes the entry line to /output/entry.txt."""

import os

OPENING = "Sorry I'm late \u2014 my alarm clock " + "unionized, demanded weekends off, "
MIDDLE = "and is currently negotiating "
CLOSING = "through my cat."

EXPECTED_LENGTH = 110


def build_entry() -> str:
    """Assemble the one-liner from its named parts."""
    text = OPENING + MIDDLE + CLOSING
    assert len(text) == EXPECTED_LENGTH, len(text)
    return text


def main() -> None:
    text = build_entry()
    try:
        os.makedirs("/output", exist_ok=True)
    except OSError:
        pass
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()

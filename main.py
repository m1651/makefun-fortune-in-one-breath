#!/usr/bin/env python3
"""Fortune in One Breath — writes one single-sentence fortune for 2026.

The fortune is a fixed, deterministic string chosen for the judge brief:
a real fortune-cookie line, wise on re-reading, memorable in rhythm,
speaking to a life of screens and speed, and generous rather than scolding.
"""

from pathlib import Path

FORTUNE = "As the feed rushes by, stand still for one quiet hour and remember who you are."

OUTPUT_PATH = Path("/output/entry.txt")


def check_gate(text: str) -> None:
    """Assert the sealed gate: UTF-8, 1-80 chars, not only whitespace.

    Also assert the brief's shape: one sentence, one line, no trailing
    newline — the judge weighs a single-sentence fortune, so the program
    itself refuses anything that is not one.
    """
    assert isinstance(text, str)
    assert 1 <= len(text) <= 80, f"length {len(text)} outside 1-80"
    assert text.strip(), "entry is only whitespace"
    text.encode("utf-8")  # raises if not valid UTF-8-encodable
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    assert text.count(".") == 1 and text.endswith("."), "entry must be one sentence"
    assert "?" not in text and "!" not in text, "entry must be one plain sentence"


def main() -> None:
    check_gate(FORTUNE)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    # Write raw UTF-8 bytes: no newline translation can ever append one.
    payload = FORTUNE.encode("utf-8")
    OUTPUT_PATH.write_bytes(payload)
    # Read back and verify byte-identical to what we intended.
    written_bytes = OUTPUT_PATH.read_bytes()
    assert written_bytes == payload, "read-back bytes differ from intended fortune"
    written = written_bytes.decode("utf-8")
    assert written == FORTUNE, "read-back differs from intended fortune"
    assert len(written_bytes) == len(FORTUNE), "byte length differs from char length"
    check_gate(written)
    print(f"wrote {len(written)} chars ({len(written_bytes)} bytes) to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Placard from 3026: a museum wall card for a 2026 shower curtain.

Writes one deadpan, single-sentence wall card to /output/entry.txt.
Standard library only, no network, deterministic output.
"""

LINE = (
    "Shower curtain, vinyl, 2026: hung to keep bathwater in the tub, "
    "it clung to bathers, grew mold in its folds, and was replaced only "
    "when the smell could no longer be blamed on the drain."
)


def main() -> None:
    text = LINE
    assert 1 <= len(text) <= 280, "entry must be 1-280 characters"
    assert "\n" not in text, "entry must be a single line"
    assert text == text.strip(), "entry must not start or end with whitespace"
    assert text.count(".") == 1, "entry must be exactly one sentence"
    assert text.endswith("."), "the single sentence must end with a period"
    assert "shower curtain" in text.lower(), "the card must name its object"
    data = text.encode("utf-8")
    with open("/output/entry.txt", "wb") as f:
        f.write(data)
    with open("/output/entry.txt", "rb") as f:
        assert f.read() == data, "written entry must be byte-identical"


if __name__ == "__main__":
    main()

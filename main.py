#!/usr/bin/env python3
"""The Funniest Thing Your Washing Machine Would Say.

Entry for the make.fun bounty
`u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3`.

The program writes one short first-person line in the washing machine's
voice to /output/entry.txt (1-280 chars, UTF-8). The judge compares entries
two at a time, weighing first whether the voice could only be a washing
machine's, then the surprise of the turn, then the bite of the attitude,
then how fast the laugh lands, then freshness.

Craft notes, against that brief:
- Machine-only voice: "pause mid-spin", "centrifuge", "sock". A fridge, a
  kettle or a doorbell could never say this; only a washing machine can.
- Surprise turn: the bus comparison flips into a hostage situation.
- One attitude throughout: indignant, theatrical, done with the owner.
- Laugh lands early ("like I'm a bus") and the line stays short.
- Fresh angle: the Add Garment pause button, not the overdone sock thief.
"""

from pathlib import Path

LINE = (
    "You hit pause mid-spin to add one sock, like I'm a bus. "
    "I am not a bus. I am a centrifuge with abandonment issues, "
    "and that sock is now a hostage."
)


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    text = LINE.strip()
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 280, f"entry must be 1-280 chars, got {len(text)}"
    out.write_text(text, encoding="utf-8")
    print(f"wrote {len(text)} chars to {out}")


if __name__ == "__main__":
    main()

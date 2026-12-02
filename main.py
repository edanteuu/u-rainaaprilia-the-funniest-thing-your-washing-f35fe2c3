#!/usr/bin/env python3
"""The Funniest Thing Your Washing Machine Would Say — revision 2.

Entry for the make.fun bounty
`u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3`.

The program writes one short first-person line in the washing machine's
voice to /output/entry.txt (1-280 chars, UTF-8). A judge model compares
the lines two at a time, weighing first whether the voice could only be
a washing machine's, then the surprise of the turn, then the bite of the
attitude, then how fast the laugh lands, then freshness.

Why this line replaced the first version ("The Hostage Sock", R1 #8,
R2 #413 of 3,374): the old line spent its middle on a bus comparison —
funny, but not washing-machine funny — and closed on a hostage sock,
an angle at least one neighbour in the judged round also used. This
revision keeps every laugh inside the spin cycle:

- Machine-only voice: a washer that walks across the floor on spin is
  something only a washing machine does; no fridge, kettle or doorbell
  can say this line.
- Surprise turn: the confession flips into laundry-room politics —
  the machine refuses to explain itself to the dryer, a character the
  reader did not expect to be in the joke.
- One attitude throughout: defiant from "Yes" to the last word.
- Fast laugh: "walked six inches" lands in the first six words, and
  the whole line is 108 characters, so nothing is throat-clearing.
- Fresh angle: spin vibration and the dryer, not the sock thief, the
  lost coin or the hostage laundry the field keeps reusing.
"""

from pathlib import Path

LINE = (
    "Yes, I walked six inches across the floor during the spin. "
    "No, I will not be explaining myself to the dryer."
)


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    text = LINE.strip()
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 280, f"entry must be 1-280 chars, got {len(text)}"
    assert text.isascii(), "entry must be plain ASCII so no judge-side decoding can mangle it"
    # Write atomically: a crash mid-write must never leave a truncated
    # entry for the judge to read.
    tmp = out.with_suffix(".tmp")
    tmp.write_text(text, encoding="utf-8")
    tmp.replace(out)
    print(f"wrote {len(text)} chars to {out}")


if __name__ == "__main__":
    main()

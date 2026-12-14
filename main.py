#!/usr/bin/env python3
"""Product Photo Prompt Formula — make.fun entry.

Writes one reusable fill-in AI image prompt formula plus one filled
example (a matte black ceramic pour-over coffee dripper) to
/output/entry.txt. Standard library only.
"""

import os
import re
import sys

ENTRY = """Swap only [PRODUCT] and [COLOUR/MATERIAL]; the rest is ready to paste.
FORMULA: Studio photo of [PRODUCT], [COLOUR/MATERIAL], on [SURFACE: light oak table], [BACKGROUND: seamless warm-white backdrop], [LIGHTING: soft diffused window light from the left], [ANGLE: 45° three-quarter view], [LENS: 85mm], [STYLE: minimalist editorial], [DETAIL: one soft shadow under the base], no text, no hands, no watermark.
EXAMPLE: Studio photo of a matte black ceramic pour-over coffee dripper, on a light oak table, seamless warm-white backdrop, soft diffused window light from the left, 45° three-quarter view, 85mm lens, minimalist editorial style, one soft shadow under the base, no text, no hands, no watermark."""


def validate_slot_order(text):
    """Check the EXAMPLE resolves every [SLOT] from the FORMULA, in order.

    The formula lists labelled slots with defaults, e.g. [SURFACE: light oak
    table]; the filled example must contain each default value, in the same
    order, and must fill the two unlabelled slots [PRODUCT] and
    [COLOUR/MATERIAL] before the first labelled one. Returns an error string
    or "" when the example matches the template slot-for-slot.
    """
    lines = text.splitlines()
    formula = next((l for l in lines if l.startswith("FORMULA: ")), None)
    example = next((l for l in lines if l.startswith("EXAMPLE: ")), None)
    if formula is None or example is None:
        return "entry needs FORMULA and EXAMPLE lines"
    slots = re.findall(r"\[([A-Z/]+): ([^\]]+)\]", formula)
    if not slots:
        return "formula has no labelled slots"
    # Unlabelled slots: the example must name a product and its
    # colour/material before the first labelled slot value appears.
    first_value = slots[0][1]
    head = example.split(first_value)[0]
    if "Studio photo of " not in head or len(head.split()) < 5:
        return "example does not fill [PRODUCT] and [COLOUR/MATERIAL]"
    # Every labelled slot's default must appear in the example, in order.
    pos = 0
    for label, value in slots:
        found = example.find(value, pos)
        if found < 0:
            return f"example does not resolve slot [{label}]"
        pos = found + len(value)
    return ""


def main():
    text = ENTRY.strip("\n")
    if not (1 <= len(text) <= 780):
        print(f"entry must be 1-780 chars, got {len(text)}", file=sys.stderr)
        return 1
    if len(text.split()) >= 120:
        print(f"entry must be under 120 words, got {len(text.split())}", file=sys.stderr)
        return 1
    slot_error = validate_slot_order(text)
    if slot_error:
        print(f"slot check failed: {slot_error}", file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

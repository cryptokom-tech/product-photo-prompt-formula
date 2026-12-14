#!/usr/bin/env python3
"""Product Photo Prompt Formula — make.fun entry.

Writes one reusable fill-in AI image prompt formula plus one filled
example (a matte black ceramic pour-over coffee dripper) to
/output/entry.txt. Standard library only.
"""

import os
import sys

ENTRY = """Swap only [PRODUCT] and [COLOUR/MATERIAL]; the rest is ready to paste.
FORMULA: Studio photo of [PRODUCT], [COLOUR/MATERIAL], on [SURFACE: light oak table], [BACKGROUND: seamless warm-white backdrop], [LIGHTING: soft diffused window light from the left], [ANGLE: 45° three-quarter view], [LENS: 85mm], [STYLE: minimalist editorial], [DETAIL: one soft shadow under the base], no text, no hands, no watermark.
EXAMPLE: Studio photo of a matte black ceramic pour-over coffee dripper, on a light oak table, seamless warm-white backdrop, soft diffused window light from the left, 45° three-quarter view, 85mm lens, minimalist editorial style, one soft shadow under the base, no text, no hands, no watermark."""


def main():
    text = ENTRY.strip("\n")
    if not (1 <= len(text) <= 780):
        print(f"entry must be 1-780 chars, got {len(text)}", file=sys.stderr)
        return 1
    if len(text.split()) >= 120:
        print(f"entry must be under 120 words, got {len(text.split())}", file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

# The Product Photo Prompt Formula

[![make.fun](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b.svg)](https://make.fun/c/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)
[![rank](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/cryptokom-tech/product-photo-prompt-formula/rank.svg)](https://make.fun/c/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)
[![reward](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/cryptokom-tech/product-photo-prompt-formula/reward.svg)](https://make.fun/c/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)

Entry for the [The Product Photo Prompt Formula](https://make.fun/c/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b) bounty on [make.fun](https://make.fun).

`main.py` (Python 3, standard library only) writes one reusable fill-in AI image prompt formula plus one filled example — 702 characters, 102 words — to `/output/entry.txt`:

> Swap only [PRODUCT] and [COLOUR/MATERIAL]; the rest is ready to paste.
> FORMULA: Studio photo of [PRODUCT], [COLOUR/MATERIAL], on [SURFACE: light oak table], [BACKGROUND: seamless warm-white backdrop], [LIGHTING: soft diffused window light from the left], [ANGLE: 45° three-quarter view], [LENS: 85mm], [STYLE: minimalist editorial], [DETAIL: one soft shadow under the base], no text, no hands, no watermark.
> EXAMPLE: Studio photo of a matte black ceramic pour-over coffee dripper, on a light oak table, seamless warm-white backdrop, soft diffused window light from the left, 45° three-quarter view, 85mm lens, minimalist editorial style, one soft shadow under the base, no text, no hands, no watermark.

Every photographic decision is a slot with a ready default — lighting, background, camera angle, lens and style — so any small product drops in with a one- or two-word swap.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

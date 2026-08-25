#!/usr/bin/env python3
"""Derive the dark-ground banner from the source banner.

The shipped banner (assets/banner.png) has a near-black "Elidia" wordmark. That
reads perfectly on the light themes (#FBF6EC, #F8FAFC) and is very nearly
invisible on the dark ones (#08081c, #000a00, #0d1117), so the desktop needs
both variants and picks one per theme.

This script exists so the dark variant is reproducible rather than a binary
someone hand-edited once and nobody can regenerate. Run it after any change to
the source banner:

    python apps/desktop/scripts/build-dark-banner.py

What it does, and why each rule is there
----------------------------------------
Only pixels right of the wordmark are touched. The colourful shield mark is
left bit-identical — it is legible on every theme already, and recolouring it
would wreck the gradient. The split is the empty column gap between mark and
wordmark, measured at x=225..259 in the source.

Ink pixels are replaced with ONE flat tone rather than blended toward it. A
weighted blend moves each pixel a different distance depending on its slight
colour cast, which turns the invisible dark mottling of the original into
visible grey grain. The alpha channel already carries the letter shapes
cleanly, so flat ink plus the original alpha gives crisp glyphs.

Very dark pixels are treated as ink regardless of hue. Saturation is an
artefact of integer rounding down there — (0, 0, 3) reports full saturation and
is visually black — and judging those by hue leaves near-black speckles behind.
"""
from __future__ import annotations

import colorsys
import pathlib
import sys

# The empty column band separating the shield mark from the wordmark.
SPLIT_X = 242

# Near-white with a faint cool cast, so the wordmark sits with the mark's
# blues rather than glaring pure white.
INK = (233, 237, 246)

# Below this value, treat a pixel as ink whatever its nominal hue.
NEAR_BLACK = 0.25
# Between NEAR_BLACK and this, require it to be reasonably neutral, so the
# "AGENT" gradient and the cyan triangle are left alone.
INK_CEILING = 0.55
MAX_INK_SATURATION = 0.50


def build(source: pathlib.Path, destination: pathlib.Path) -> int:
    from PIL import Image

    image = Image.open(source).convert("RGBA")
    width, height = image.size
    pixels = image.load()
    recoloured = 0

    for y in range(height):
        for x in range(SPLIT_X, width):
            r, g, b, alpha = pixels[x, y]
            if alpha == 0:
                continue
            _, saturation, value = colorsys.rgb_to_hsv(r / 255, g / 255, b / 255)
            is_ink = value < NEAR_BLACK or (
                value < INK_CEILING and saturation < MAX_INK_SATURATION
            )
            if is_ink:
                pixels[x, y] = (*INK, alpha)
                recoloured += 1

    destination.parent.mkdir(parents=True, exist_ok=True)
    image.save(destination)
    return recoloured


def main() -> int:
    root = pathlib.Path(__file__).resolve().parents[3]
    source = root / "assets" / "banner.png"
    destination = root / "apps" / "desktop" / "public" / "banner-dark.png"

    if not source.is_file():
        print(f"source banner not found: {source}", file=sys.stderr)
        return 1

    recoloured = build(source, destination)
    print(f"recoloured {recoloured} ink pixels -> {destination}")

    # The mark must come through untouched; assert it rather than assume it.
    from PIL import Image

    original = Image.open(source).convert("RGBA").load()
    produced = Image.open(destination).convert("RGBA").load()
    height = Image.open(source).height
    for y in range(height):
        for x in range(SPLIT_X):
            if original[x, y] != produced[x, y]:
                print(f"shield mark changed at ({x}, {y}) — aborting", file=sys.stderr)
                return 1
    print("shield mark verified unchanged")
    return 0


if __name__ == "__main__":
    sys.exit(main())

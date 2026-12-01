#!/usr/bin/env python3
"""Pitch the 1 kg High-Protein Pizza (make.fun bounty).

Writes one short, deterministic pitch for a 1 kg high-protein pizza
to /output/entry.txt (UTF-8, 1-600 characters).

The pitch is a fixed string: no randomness, no network, no clock,
so every run produces byte-identical output.

Protein maths behind the pitch (all believable, shop-bought values):
250 g Greek yoghurt (~10 g/100 g) = 25 g; 250 g self-raising flour
(~10 g/100 g) = 25 g; 200 g chicken breast (~31 g/100 g) = 62 g;
150 g mozzarella (~22 g/100 g) = 33 g; passata ~1 g. Total ~146 g,
pitched as "around 145 g". Ingredients sum to 950 g + oil/herbs = 1 kg.
"""

import os

PITCH = (
    "One kilo of pizza. Around 145 g of protein. No compromise, no cardboard crust.\n"
    "\n"
    "Mix 250 g Greek yoghurt with 250 g self-raising flour, knead for two minutes, "
    "and you have a soft, chewy base that crisps at the edges. "
    "Spread 100 g tomato passata, scatter 200 g sliced chicken breast and 150 g torn "
    "mozzarella, then bake at 220 \u00b0C for 15 minutes until the cheese bubbles and browns.\n"
    "\n"
    "Every slice is juicy, cheesy, properly pizza \u2014 and one quarter of it carries "
    "about 36 g of protein. One tray, one kilo, dinner and tomorrow's lunch sorted. "
    "Bake it tonight."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(PITCH)
    print(f"Wrote {len(PITCH)} characters to {path}")


if __name__ == "__main__":
    main()

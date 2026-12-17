#!/usr/bin/env python3
"""Midnight Pantry Rescue Recipe Cards entry.

Writes one structured recipe card to /output/entry.txt (the file the
make.fun gate reads), falling back to ./output/entry.txt for local runs.
The card is a savoury oat congee: a real midnight dish from cupboard
staples, with exact ratios, a timed step-by-step method and one pro tip.
"""

import os

ENTRY = """MIDNIGHT SAVOURY OAT CONGEE — 1 bowl, 8 minutes
No cooked rice, no shop run: oats go silky like congee.

Ratio 1 : 6 : 1
50g rolled oats · 300ml water · 1/2 stock cube
1 egg · 2 tsp soy sauce · 1 tsp sesame oil
1/2 tsp chilli flakes/oil · pinch of sugar
Optional: 40g frozen peas or a handful of spinach.

Method
1. Toast oats dry, medium heat, 60 seconds, until nutty.
2. Add water + stock cube. Simmer 4 minutes, stirring twice. It should pour like thick soup, never stand like porridge.
3. Add peas if using. Crack in the egg, wait 20 seconds, swirl once: soft ribbons, not scramble. Off the heat.
4. Stir in soy, sugar, chilli. Rest 2 minutes — it thickens as it sits. Sesame oil last, on top, never cooked in.

Pro tip: too thick after resting? Loosen with hot water, 1 tbsp at a time. Cold water turns it gluey; hot keeps it silky.
"""


def main() -> None:
    # The graded artifact goes out first, before any console chatter.
    try:
        os.makedirs("/output", exist_ok=True)
        target = "/output/entry.txt"
        with open(target, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        os.makedirs("output", exist_ok=True)
        target = os.path.join("output", "entry.txt")
        with open(target, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    # Rubric guard: the card must stay in the 600-950 character band
    # (hard gate cap is 1000), so a future edit cannot silently break it.
    if not 600 <= len(ENTRY) <= 950:
        raise SystemExit(f"entry is {len(ENTRY)} chars, outside 600-950")
    print(f"wrote {target} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()

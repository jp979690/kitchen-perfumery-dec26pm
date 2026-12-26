#!/usr/bin/env python3
"""Kitchen Perfumery: An Inspired-by Black Opium Recipe

Coffee, vanilla and white flowers: a 30 g kitchen perfume, grams and curing included.
"""
import os

TEXT = "30 g batch, inspired by Black Opium's notes (original recipe): coffee absolute 1.2 g, vanilla extract (10-fold) 2.4 g, jasmine absolute 0.5 g, orange blossom water 1.0 g, cedarwood oil 0.8 g, patchouli oil 0.6 g, pink pepper oil 0.25 g, pear flavouring 0.4 g, perfumer's alcohol to 30 g. Stir oils into alcohol in a dark glass bottle, add vanilla and coffee last, shake 1 minute, rest 48 h, shake again, macerate 3 weeks cool and dark, shaking weekly; cure 1 more week, filter through a coffee filter, bottle in a spray vial. Patch test: one spray on inner elbow, wait 24 h; skip if red or itchy, keep off broken skin and out of eyes. Sweet coffee-vanilla opening, white flowers in the middle, warm woody dry-down."
assert len(TEXT) + 1 <= 1000


def main() -> None:
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as h:
        h.write(TEXT + "\n")


if __name__ == "__main__":
    main()

# Revision 2026-12-26 afternoon: re-ran locally, output verified.

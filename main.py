#!/usr/bin/env python3
"""Good Girl, Inspired: A Kitchen Perfumery Recipe.

Writes one inspired-by DIY perfume recipe (<=1000 characters) to
/output/entry.txt in the grader. For local testing, an output path may be
given as argv[1] or via OUTPUT_PATH; otherwise, when /output does not
exist, the recipe falls back to ./entry.txt. The /output directory itself
is never created, removed, or chmodded -- only the file written inside it.
"""

import os
import sys

# Batch maths (grams): concentrate 2.30+1.90+0.65+0.55+1.00+0.80+1.80 = 9.00
# Carrier 39.50+1.50 = 41.00. Total batch = 50.00 g, concentrate = 18%.
RECIPE = (
    "Good Girl, inspired-by (not the original formula): white flowers "
    "over a cosy coffee-cacao base, one 50.00 g batch (18% concentrate).\n\n"
    "Weigh (0.01 g scale) cosmetic-grade oils/absolutes: tuberose "
    "2.30 g (creamy floral heart), jasmine sambac 1.90 g (bright floral "
    "heart), coffee 0.65 g (dark roasted middle), cacao 0.55 g (soft "
    "chocolate middle), almond 1.00 g (sweet nutty base), tonka bean "
    "0.80 g (warm sweet base), vanilla 1.80 g (creamy sweet base). "
    "Carrier only, not notes: perfumer's alcohol 39.50 g + distilled "
    "water 1.50 g.\n\n"
    "Add carrier to a clean glass bottle; stir in tonka, vanilla, cacao "
    "until dissolved, then coffee, almond, florals last. Seal, label/date "
    "it, keep dark and cool, shake daily, macerate 21 days, coffee-filter, "
    "rest 48 hours.\n\n"
    "Patch-test inner elbow, wait 24 hours; stop if red or itchy. Avoid "
    "broken/irritated skin and eyes. Almond (nut) and tonka (coumarin) "
    "may cause allergy; sensitive skin or pregnancy: check first. "
    "Flammable: keep from flame."
)


def output_path():
    if len(sys.argv) > 1 and sys.argv[1]:
        return sys.argv[1]
    env_path = os.environ.get("OUTPUT_PATH")
    if env_path:
        return env_path
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    return os.path.join(os.getcwd(), "entry.txt")


def main():
    path = output_path()
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(RECIPE)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()

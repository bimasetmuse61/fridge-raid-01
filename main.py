"""Fridge Raid Breakfast: The $5 Student Recipe Contest.

Writes a complete 10-minute, high-protein student breakfast recipe
to /output/entry.txt. Pure standard library, deterministic,
no network access.
"""

import os

ENTRY = (
    "FRIDGE-RAID POWER MUG (10 minutes, ~28 g protein)\n"
    "Ingredients (1 serving): 2 eggs; 1/2 cup cottage cheese (120 g); "
    "1/2 cup rolled oats (40 g); 1/2 cup milk (120 ml); 1 small banana, "
    "sliced; 1 tbsp peanut butter (16 g); pinch of salt.\n"
    "Steps: 1) Crack the eggs into a large microwave-safe mug and whisk "
    "with the milk and salt until smooth. 2) Stir in the oats and cottage "
    "cheese. 3) Microwave on high 90 seconds, stir, then 60 seconds more "
    "until just set. 4) Top with banana slices and peanut butter. 5) Eat "
    "straight from the mug \u2014 one dish, zero washing-up drama.\n"
    "Protein per serving: about 28 g (eggs 12 g, cottage cheese 11 g, "
    "oats 5 g). Cost: under $1.50. Why it wins: real food, one mug, ten "
    "minutes, and enough protein to survive a morning of lectures."
)

# Gate limit from competition.yaml: the entry must be 1..1000 characters.
assert 1 <= len(ENTRY) <= 1000, "entry outside gate limits"

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()

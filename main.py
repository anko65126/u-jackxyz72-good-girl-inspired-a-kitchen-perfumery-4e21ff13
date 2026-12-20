"""Good Girl-inspired kitchen perfumery recipe entry.

Writes one beginner recipe (1000 characters or fewer) to
/output/entry.txt, built only from the public notes: almond, coffee,
tuberose, jasmine sambac, tonka bean, cacao and vanilla.
"""

import os

RECIPE = (
    "Good Girl-inspired kitchen perfume, 10 ml. You need a 0.01 g scale, "
    "a dark glass bottle, droppers, 8.5 g perfumer's alcohol (or 190-proof "
    "vodka), and fragrance oils for the public notes: almond "
    "0.15 g, coffee 0.20 g, tuberose 0.30 g, jasmine sambac 0.25 g, tonka "
    "bean 0.25 g, cacao 0.15 g, vanilla 0.20 g (1.5 g total, 15% strength). "
    "1) Weigh base notes first (tonka, cacao, vanilla), then heart notes "
    "(tuberose, jasmine sambac), then top notes (almond, coffee) into the "
    "bottle. 2) Add half the alcohol, cap, shake 30 seconds, rest 24 hours. "
    "3) Add the rest of the alcohol and shake again. Macerate in a cool, "
    "dark drawer for 14 days, shaking gently every 2 days, then cure 7 more "
    "days before judging: the coffee softens and the tuberose rounds out. "
    "Patch test first: one drop on the inner elbow, wait 24 hours, and stop "
    "if it turns red or itchy. Keep off broken skin, away from eyes and "
    "flames, and label the bottle with date and ingredients. "
    "Inspired-by only, not the original."
)


def build_recipe():
    """Return the recipe text, guaranteed inside the 1000-character gate."""
    text = " ".join(RECIPE.split())
    assert 1 <= len(text) <= 1000, len(text)
    for note in ("almond", "coffee", "tuberose", "jasmine sambac",
                 "tonka", "cacao", "vanilla"):
        assert note in text, note
    return text


def main():
    os.makedirs("/output", exist_ok=True)
    text = build_recipe()
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)
    print(f"wrote {len(text)} characters")


if __name__ == "__main__":
    main()

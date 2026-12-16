#!/usr/bin/env python3
"""Write the Kitchen Perfumery entry text to the output file."""

import os
from pathlib import Path

LINES = [
    "Kitchen Perfumery: Inspired by Bleu de Chanel",
    "An original woody-citrus recipe, not the proprietary formula. Makes 30.0g; weigh oils on a 0.1g kitchen scale.",
    "Top: lemon 0.8g, mint 0.4g.",
    "Heart: grapefruit 0.8g, ginger 0.6g.",
    "Base: cedarwood 1.4g, sandalwood 1.2g, incense 0.8g.",
    "Carrier: perfumer's alcohol 24.0g. Oils total 6.0g.",
    "Method: Tare a clean dark glass bottle on the scale. Add the base oils first, then heart, then top, taring between each. Swirl gently, pour in the alcohol, cap and shake 30 seconds. Label with the date. Macerate in a cool dark cupboard for 14 days, shaking briefly every 2-3 days. Rest 2 days, then decant into a spray bottle.",
    "Patch test: dab a little finished perfume on your inner arm, wait 24 hours, and stop use if redness or itching appears.",
]

ENTRY = "\n".join(LINES) + "\n"

REQUIRED_NOTES = (
    "lemon",
    "grapefruit",
    "mint",
    "ginger",
    "cedarwood",
    "sandalwood",
    "incense",
)


def validate(text):
    assert 1 <= len(text) <= 800, f"entry length out of range: {len(text)}"
    assert text.strip(), "entry must not be only whitespace"
    lowered = text.lower()
    for note in REQUIRED_NOTES:
        assert note in lowered, f"missing note: {note}"
    # Ingredient weights (grams) exactly as stated in the recipe lines.
    weights = {
        "lemon": 0.8,
        "mint": 0.4,
        "grapefruit": 0.8,
        "ginger": 0.6,
        "cedarwood": 1.4,
        "sandalwood": 1.2,
        "incense": 0.8,
        "perfumer's alcohol": 24.0,
    }
    for ingredient, grams in weights.items():
        assert f"{ingredient} {grams:.1f}g" in lowered, (
            f"missing weight for {ingredient}: {grams:.1f}g"
        )
    total = round(sum(weights.values()), 10)
    assert total == 30.0, f"ingredient weights total {total}g, expected 30.0g"


def main():
    validate(ENTRY)
    destination = Path(os.environ.get("ENTRY_OUTPUT_PATH", "/output/entry.txt"))
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(ENTRY, encoding="utf-8", newline="\n")
    print(f"wrote {len(ENTRY)} characters to {destination}")


if __name__ == "__main__":
    main()

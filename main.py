#!/usr/bin/env python3
"""Write the Kitchen Perfumery entry to /output/entry.txt."""

import os
from pathlib import Path

ENTRY = """Kitchen Perfumery: Inspired by Bleu de Chanel
An original woody-citrus recipe, not the proprietary formula. Makes 30.0g; weigh oils on a 0.1g kitchen scale.
Top: lemon 0.8g, mint 0.4g.
Heart: grapefruit 0.8g, ginger 0.6g.
Base: cedarwood 1.4g, sandalwood 1.2g, incense 0.8g.
Carrier: perfumer's alcohol 24.0g. Oils total 6.0g.
Method: Tare a clean dark glass bottle on the scale. Add the base oils first, then heart, then top, taring between each. Swirl gently, pour in the alcohol, cap and shake 30 seconds. Label with the date. Macerate in a cool dark cupboard for 14 days, shaking briefly every 2-3 days. Rest 2 days, then decant into a spray bottle.
Patch test: dab a little finished perfume on your inner arm, wait 24 hours, and stop use if redness or itching appears.
"""

NOTES = ("lemon", "grapefruit", "mint", "ginger", "cedarwood", "sandalwood", "incense")


def validate(text: str) -> None:
    assert 1 <= len(text) <= 800, f"entry length {len(text)} outside 1-800"
    assert text.strip(), "entry must not be whitespace only"
    lowered = text.lower()
    for note in NOTES:
        assert note in lowered, f"missing note: {note}"


def main() -> None:
    validate(ENTRY)
    output_path = Path(os.environ.get("ENTRY_OUTPUT_PATH", "/output/entry.txt"))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()

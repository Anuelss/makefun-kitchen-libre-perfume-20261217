#!/usr/bin/env python3
"""Write a short original Libre-inspired kitchen perfume recipe."""

import os
from pathlib import Path

ENTRY = """Lavender Freedom — one 30 g spray bottle
Original inspired-by blend, not Libre's proprietary formula. Use a 0.01 g scale.

TOP: lavender 0.75 g; mandarin 0.50 g; blackcurrant bud 0.25 g; petitgrain 0.40 g.
HEART: lavender 0.50 g; orange blossom (neroli) 0.50 g; jasmine 0.35 g.
BASE: musk fragrance oil 0.40 g; vanilla oleoresin 0.40 g; cedarwood 0.25 g; ambergris substitute (ambroxan) 0.20 g.
Perfumer's alcohol 25.50 g. Total 30.00 g. (Oils/absolutes unless stated.)

Mix base, heart, then top in a clean glass; add alcohol, swirl 1 minute, funnel into a dark spray bottle and cap.
Macerate 14 days in a cool dark cupboard; shake gently daily for week one, then leave alone.
Patch test on the inner elbow; wait 24 hours and do not use if redness, itching, or burning appears.
"""


INGREDIENT_GRAMS = (
    0.75, 0.50, 0.25, 0.40,  # top
    0.50, 0.50, 0.35,        # heart
    0.40, 0.40, 0.25, 0.20,  # base
    25.50,                   # perfumer's alcohol
)
REQUIRED_NOTES = (
    "lavender", "mandarin", "blackcurrant", "petitgrain",
    "orange blossom", "jasmine", "musk", "vanilla", "cedar", "ambergris",
)


def verify(text: str) -> None:
    if not 1 <= len(text) <= 800 or not text.strip():
        raise ValueError(f"entry must be 1-800 characters, got {len(text)}")
    if abs(sum(INGREDIENT_GRAMS) - 30.00) > 1e-9:
        raise ValueError("ingredient grams must total 30.00 g")
    lowered = text.lower()
    missing = [note for note in REQUIRED_NOTES if note not in lowered]
    if missing:
        raise ValueError(f"missing notes: {', '.join(missing)}")
    if "patch test" not in lowered or "macerate" not in lowered:
        raise ValueError("entry needs maceration and patch-test guidance")


def main() -> None:
    verify(ENTRY)
    output = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")
    written = output.read_text(encoding="utf-8")
    if written != ENTRY:
        raise ValueError("read-back does not match the entry text")
    verify(written)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""The Perfect Iced Matcha Latte in Grams: one short recipe, in grams.

Gate (RULES.txt): /output/entry.txt must be UTF-8 text of 1 to 500
characters, not only white space. The judge then compares entries on, in
order: a short simple DIY iced matcha latte in grams using ceremonial
matcha, water, milk and sweetener, with whisking and layering steps and
a temperature or ratio tip; clear gram quantities that make a balanced
drink a person can actually follow; short and simple, no unnecessary
ingredients or steps; whisking and layering explained in clear order;
one specific, accurate temperature or ratio tip.

Ratio reasoning, checked against how matcha actually behaves:
- 4 g ceremonial matcha (about 2 teaspoons) is cafe-strength for one
  glass: 2 g tastes thin and milky once ice melts, 6 g turns harsh and
  grassy and wastes an expensive powder.
- 60 g water is a 1:15 matcha-to-water slurry: enough to whisk smooth
  and frothy without lumps, concentrated enough that it still layers
  and flavours 180 g of milk instead of watering the drink down.
- 180 g cold whole milk plus 60 g water plus 120 g ice fills a tall
  glass and leaves room for melt; the milk fat rounds matcha's
  bitterness, which skim milk does not.
- 12 g sugar is about 5% of the liquid: clearly sweet against matcha's
  bitterness, not syrupy. It is stirred into the warm slurry, where it
  dissolves fully, instead of into cold milk, where it stays gritty.
- Sifting first is the anti-clump step: matcha is electrostatically
  clingy and forms dry-centred lumps that whisking alone cannot break.
  A fast zigzag (M/W) whisk for about 20 seconds, not circles, builds
  the fine foam and suspends the powder evenly.
- Layering order is ice, then milk, then matcha poured slowly over
  the ice: the ice brakes the pour so the green slurry floats as a
  distinct layer instead of plunging and clouding the milk at once.
  Stirring before drinking is stated so the layer is presentation,
  not a first sip of pure concentrate.
- The one tip is temperature: boiling water scorches ceremonial
  matcha bitter and dulls its colour; 75 C extracts sweetness and
  keeps it bright green. Much cooler and the powder will not bloom
  or froth properly.

Drafts considered and rejected:
- "2 tsp matcha, 1/4 cup hot water, 3/4 cup milk, honey to taste..."
  Rejected: cups and "to taste" fail the brief's grams requirement
  and give the judge nothing accurate to weigh.
- A 3 g / 30 g / 200 g version. Rejected: a 1:10 slurry is a thick
  paste that clumps, and 3 g disappears under 200 g of milk and melt.
- Sweetening the cold milk and shaking everything in a jar. Rejected:
  sugar stays gritty in cold milk, shaking gives no whisked foam and
  no layer, so two judged steps vanish.
- Adding vanilla, salt and a matcha cold-foam top. Rejected: extra
  ingredients and steps the brief penalises; garnish for its own sake.
- A ratio tip ("keep matcha:milk at 1:45") instead of temperature.
  Rejected: true but already embodied in the quantities, while the
  75 C tip prevents the commonest home mistake, boiling water.

Chosen text: under the 500-character gate, every quantity in grams,
whisking before layering in the order the drink is made, one tip.
"""

import os
import re
from pathlib import Path

LINES = (
    "Iced Matcha Latte (1 glass)",
    "4g ceremonial matcha, 60g water, 180g cold whole milk, "
    "12g sugar, 120g ice.",
    "1. Sift matcha into a bowl. Add the 60g water at 75°C and whisk "
    "fast in a zigzag for 20 seconds until smooth and frothy, with no "
    "lumps; stir in sugar until dissolved.",
    "2. Fill a glass with ice, pour in milk, then slowly pour matcha "
    "over the ice so it layers on top. Stir before drinking.",
    "Tip: Never use boiling water—it scorches matcha bitter and dull; "
    "75°C keeps it sweet and bright.",
)

ENTRY = "\n".join(LINES)

MAX_CHARS = 500

# The four brief ingredients plus ice, each with a gram quantity.
REQUIRED = (
    r"4g ceremonial matcha",
    r"60g water",
    r"180g cold whole milk",
    r"12g sugar",
    r"120g ice",
    r"whisk",
    r"layers",
    r"Tip:",
    r"75°C",
)


def validate(text: str) -> str:
    """Enforce the gate plus the brief's parts; return text."""
    if not isinstance(text, str):
        raise TypeError("entry must be a string")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    text.encode("utf-8")  # raises if not encodable as UTF-8
    for line in text.split("\n"):
        if line != line.strip() or not line:
            raise ValueError("no blank lines or edge white space allowed")
    for pattern in REQUIRED:
        if not re.search(pattern, text):
            raise ValueError(f"entry is missing required part: {pattern}")
    if text.count("Tip:") != 1:
        raise ValueError("entry must carry exactly one tip")
    return text


def main() -> None:
    text = validate(ENTRY)
    output = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(text + "\n", encoding="utf-8")
    print(f"wrote {len(text)} characters to {output}")


if __name__ == "__main__":
    main()

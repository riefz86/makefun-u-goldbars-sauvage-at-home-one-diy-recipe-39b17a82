#!/usr/bin/env python3
"""Sauvage at Home: One DIY Recipe — writes the recipe text to /output/entry.txt."""
import os

ENTRY = """Sauvage at Home - 30 ml Eau de Toilette (~15%)

Concentrate (~4.5 ml oils): bergamot essential oil 12 drops; lavender essential oil 8 drops; Sichuan pepper CO2 extract 4 drops; star anise essential oil 3 drops; ambroxan 0.30 g (or 60 drops of a 10% ambroxan dilution); vanilla absolute 4 drops.

Mix in order: dissolve the ambroxan in 25 ml perfumer's alcohol (96%), stir in the vanilla, then the heart oils (lavender, Sichuan pepper, star anise), then the bergamot last. Cap, shake, and macerate 14 days in a cool dark cupboard, shaking daily. Chill-filter through a coffee filter, then top up with alcohol to 30 ml - final concentration ~15% Eau de Toilette.

Safety: patch-test one diluted drop on your inner arm and wait 24 hours; never apply undiluted oils. The alcohol is highly flammable - no flames, and mix by an open window. Store the bottle upright, away from heat and sunlight; use within 12 months."""

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {len(ENTRY)} chars to {path}")

if __name__ == "__main__":
    main()

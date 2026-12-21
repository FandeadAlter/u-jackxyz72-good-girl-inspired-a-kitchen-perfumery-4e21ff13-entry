#!/usr/bin/env python3
"""Write one Good Girl-inspired kitchen perfumery recipe to /output/entry.txt."""

import os

RECIPE = """Good Girl, Inspired — 30.0 g perfume
Skin-safe oils/absolutes only; no other scent. Obey supplier skin limits—replace any reduction with alcohol.
Bright floral heart: jasmine sambac 1.0 g, tuberose 0.9 g.
Coffee-cacao middle: coffee 0.6 g, cacao 0.6 g.
Sweet base: almond 0.7 g, tonka bean 0.6 g, vanilla 0.6 g.
Carrier: perfumer's alcohol (190-proof ethanol) 25.0 g. Total 30.0 g, 17% scent.
1. Gloves on; tare a dry 50 ml dark-glass spray bottle on a 0.01 g scale.
2. Weigh base, middle, then heart, taring between each; swirl 30 seconds.
3. Add alcohol, cap, shake 30 seconds. Label name/date; keep from flame.
4. Macerate 14 days in dark cupboard at 18-22°C; shake 10 seconds daily for 7 days, then every other day.
5. Rest 48 hours; if cloudy, rest 2 more days. Never add water.
6. Patch test: pea-sized spray inside one elbow; wait 24 hours. If red, itchy or burning, wash off, do not use. Avoid eyes/broken skin; do not ingest; keep from children.
"""


def main() -> None:
    output = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    directory = os.path.dirname(os.path.abspath(output))
    os.makedirs(directory, exist_ok=True)
    with open(output, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(RECIPE)
    print(RECIPE, end="")


if __name__ == "__main__":
    main()

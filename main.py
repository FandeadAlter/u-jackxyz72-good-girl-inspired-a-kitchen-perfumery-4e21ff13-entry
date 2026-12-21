#!/usr/bin/env python3
"""Write one Good Girl-inspired kitchen perfumery recipe to /output/entry.txt.

The recipe is assembled from structured ingredient data rather than stored
as one opaque string, so the batch arithmetic (scent load, carrier weight,
total) is computed and checked every run. Only the seven public Good Girl
notes are used; nothing else is added for scent.
"""

import os
from dataclasses import dataclass

BATCH_GRAMS = 30.0


@dataclass(frozen=True)
class Ingredient:
    name: str
    grams: float


@dataclass(frozen=True)
class Layer:
    label: str
    ingredients: tuple[Ingredient, ...]

    @property
    def grams(self) -> float:
        return sum(item.grams for item in self.ingredients)

    def line(self) -> str:
        weighed = ", ".join(
            f"{item.name} {item.grams:.1f} g" for item in self.ingredients
        )
        return f"{self.label}: {weighed}."


# Listed top-down for reading; step 2 weighs them in reverse (base first).
LAYERS = (
    Layer(
        "Bright floral heart",
        (Ingredient("jasmine sambac", 1.0), Ingredient("tuberose", 0.9)),
    ),
    Layer(
        "Coffee-cacao middle",
        (Ingredient("coffee", 0.6), Ingredient("cacao", 0.6)),
    ),
    Layer(
        "Sweet base",
        (
            Ingredient("almond", 0.7),
            Ingredient("tonka bean", 0.6),
            Ingredient("vanilla", 0.6),
        ),
    ),
)

CARRIER_NAME = "perfumer's alcohol (190-proof ethanol)"

SAFETY_LINE = (
    "Skin-safe oils/absolutes only; no other scent. "
    "Obey supplier skin limits—replace any reduction with alcohol."
)

STEPS = (
    "Gloves on; tare a dry 50 ml dark-glass spray bottle on a 0.01 g scale.",
    "Weigh base, middle, then heart, taring between each; swirl 30 seconds.",
    "Add alcohol, cap, shake 30 seconds. Label name/date; keep from flame.",
    "Macerate 14 days in dark cupboard at 18-22°C; shake 10 seconds daily "
    "for 7 days, then every other day.",
    "Rest 48 hours; if cloudy, rest 2 more days. Never add water.",
    "Patch test: pea-sized spray inside one elbow; wait 24 hours. If red, "
    "itchy or burning, wash off, do not use. Avoid eyes/broken skin; do "
    "not ingest; keep from children.",
)


def scent_grams() -> float:
    return sum(layer.grams for layer in LAYERS)


def carrier_grams() -> float:
    return BATCH_GRAMS - scent_grams()


def carrier_line() -> str:
    scent_percent = round(scent_grams() / BATCH_GRAMS * 100)
    return (
        f"Carrier: {CARRIER_NAME} {carrier_grams():.1f} g. "
        f"Total {BATCH_GRAMS:.1f} g, {scent_percent}% scent."
    )


# The brief allows exactly these public notes and no other scent, so the
# structured data is checked against the set before anything is written.
ALLOWED_NOTES = frozenset(
    {
        "almond",
        "coffee",
        "tuberose",
        "jasmine sambac",
        "tonka bean",
        "cacao",
        "vanilla",
    }
)


def validate_recipe() -> None:
    used = {item.name for layer in LAYERS for item in layer.ingredients}
    assert used == ALLOWED_NOTES, f"notes drifted from the brief: {used}"
    assert all(item.grams > 0 for layer in LAYERS for item in layer.ingredients)
    assert abs(scent_grams() + carrier_grams() - BATCH_GRAMS) < 1e-9


def build_recipe() -> str:
    validate_recipe()
    lines = [
        f"Good Girl, Inspired — {BATCH_GRAMS:.1f} g perfume",
        SAFETY_LINE,
        *(layer.line() for layer in LAYERS),
        carrier_line(),
        *(f"{number}. {step}" for number, step in enumerate(STEPS, start=1)),
    ]
    return "\n".join(lines) + "\n"


def write_recipe(recipe: str, output: str) -> None:
    directory = os.path.dirname(os.path.abspath(output))
    os.makedirs(directory, exist_ok=True)
    with open(output, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(recipe)


def main() -> None:
    recipe = build_recipe()
    write_recipe(recipe, os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    print(recipe, end="")


if __name__ == "__main__":
    main()

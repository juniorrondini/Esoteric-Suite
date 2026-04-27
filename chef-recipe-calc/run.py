"""Portable runner for the Chef recipe calculator."""

from __future__ import annotations

import argparse
from dataclasses import dataclass


BASE_SERVINGS = 2
CONVERSIONS = {
    ("cup", "tbsp"): 16.0,
    ("tbsp", "tsp"): 3.0,
    ("cup", "ml"): 240.0,
    ("tbsp", "ml"): 15.0,
    ("tsp", "ml"): 5.0,
}


@dataclass(frozen=True)
class Ingredient:
    amount: float
    unit: str
    name: str


BASE_RECIPE = [
    Ingredient(2, "cup", "flour"),
    Ingredient(1, "cup", "milk"),
    Ingredient(1, "", "egg"),
    Ingredient(2, "tbsp", "sugar"),
    Ingredient(1, "tsp", "baking powder"),
]


def format_amount(value: float) -> str:
    return str(int(value)) if value.is_integer() else f"{value:.2f}".rstrip("0").rstrip(".")


def convert(amount: float, source: str, target: str) -> float:
    if source == target:
        return amount
    key = (source, target)
    if key in CONVERSIONS:
        return amount * CONVERSIONS[key]
    reverse = (target, source)
    if reverse in CONVERSIONS:
        return amount / CONVERSIONS[reverse]
    raise ValueError(f"No conversion from {source} to {target}")


def unit_label(unit: str, amount: float) -> str:
    if not unit:
        return ""
    if unit in {"tbsp", "tsp"}:
        return unit
    if amount == 1:
        return unit
    return f"{unit}s"


def ingredient_label(item: Ingredient, amount: float) -> str:
    if not item.unit and amount != 1:
        return f"{format_amount(amount)} {item.name}s"
    label = unit_label(item.unit, amount)
    parts = [format_amount(amount), label, item.name]
    return " ".join(part for part in parts if part)


def scale_recipe(servings: int) -> None:
    factor = servings / BASE_SERVINGS
    print(f"Chef Recipe Calc: pancakes for {servings}")
    for item in BASE_RECIPE:
        amount = item.amount * factor
        print(f"- {ingredient_label(item, amount)}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Chef recipe calculator")
    subparsers = parser.add_subparsers(dest="command")

    scale = subparsers.add_parser("scale", help="Scale the demo recipe")
    scale.add_argument("--servings", type=int, default=4)

    conversion = subparsers.add_parser("convert", help="Convert kitchen units")
    conversion.add_argument("amount", type=float)
    conversion.add_argument("source")
    conversion.add_argument("target")

    args = parser.parse_args()

    if args.command == "convert":
        result = convert(args.amount, args.source, args.target)
        print(f"{format_amount(args.amount)} {args.source} = {format_amount(result)} {args.target}")
    else:
        scale_recipe(getattr(args, "servings", 4))


if __name__ == "__main__":
    main()

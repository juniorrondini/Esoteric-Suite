"""Portable runner for the Rockstar tax calculator."""

from __future__ import annotations

import argparse
from decimal import Decimal, ROUND_HALF_UP


RATE = Decimal("0.17")


def calculate_tax(salary: Decimal) -> Decimal:
    if salary < 0:
        raise ValueError("Salary must be zero or greater")
    return (salary * RATE).quantize(Decimal("1"), rounding=ROUND_HALF_UP)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Rockstar Tax Calculator")
    parser.add_argument("command", choices=["salary", "tax"], help="Input type")
    parser.add_argument("amount", help="Salary amount")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    try:
        salary = Decimal(args.amount)
        tax = calculate_tax(salary)
    except Exception as exc:
        raise SystemExit(f"Invalid salary: {exc}") from exc

    print(f"Tax due: {tax}")


if __name__ == "__main__":
    main()


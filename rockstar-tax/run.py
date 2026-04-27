"""Smoke runner for the Rockstar tax calculator."""

from __future__ import annotations

from tax import calculate_tax
from decimal import Decimal


def main() -> None:
    salary = Decimal("5000")
    print(f"salary {salary}")
    print(f"Tax due: {calculate_tax(salary)}")


if __name__ == "__main__":
    main()


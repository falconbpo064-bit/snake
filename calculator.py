#!/usr/bin/env python3
"""A small command-line calculator.

Usage examples:
  python calculator.py 2 + 3
  python calculator.py 10 / 4
"""

from __future__ import annotations

import argparse
import operator
from typing import Callable

Operation = Callable[[float, float], float]

OPERATIONS: dict[str, Operation] = {
    "+": operator.add,
    "-": operator.sub,
    "*": operator.mul,
    "/": operator.truediv,
}


def calculate(left: float, op: str, right: float) -> float:
    """Compute `left op right` for supported operators."""
    if op not in OPERATIONS:
        raise ValueError(f"Unsupported operator: {op}")

    if op == "/" and right == 0:
        raise ZeroDivisionError("Cannot divide by zero")

    return OPERATIONS[op](left, right)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Simple calculator")
    parser.add_argument("left", type=float, help="Left-hand number")
    parser.add_argument("operator", choices=OPERATIONS.keys(), help="Operator")
    parser.add_argument("right", type=float, help="Right-hand number")
    return parser


def main() -> None:
    args = build_parser().parse_args()
    result = calculate(args.left, args.operator, args.right)

    # Show integer-like values without decimal noise.
    if float(result).is_integer():
        print(int(result))
    else:
        print(result)


if __name__ == "__main__":
    main()

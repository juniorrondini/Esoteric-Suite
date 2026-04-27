"""Deterministic maze demo for the Befunge module."""

from __future__ import annotations

import argparse


def build_maze(width: int, height: int) -> list[str]:
    width = max(7, width | 1)
    height = max(7, height | 1)
    grid = [["#" for _ in range(width)] for _ in range(height)]

    for y in range(1, height - 1):
        for x in range(1, width - 1):
            if y % 2 == 1 or (x + y) % 5 == 0:
                grid[y][x] = "."

    grid[1][1] = "S"
    grid[height - 2][width - 2] = "E"
    return ["".join(row) for row in grid]


def main() -> None:
    parser = argparse.ArgumentParser(description="Befunge maze demonstrator")
    parser.add_argument("--width", type=int, default=19)
    parser.add_argument("--height", type=int, default=9)
    args = parser.parse_args()

    print("Befunge Maze")
    for row in build_maze(args.width, args.height):
        print(row)


if __name__ == "__main__":
    main()


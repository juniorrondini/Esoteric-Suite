"""Portable ArnoldC-style motivator."""

from __future__ import annotations

import argparse


QUOTES = [
    "GET TO THE TERMINAL",
    "NO BUGS, ONLY FEATURES THAT NEED DISCIPLINE",
    "COME WITH ME IF YOU WANT TO SHIP",
    "YOUR BUILD WILL BE BACK",
    "STOP WHINING AND DEPLOY",
]


def main() -> None:
    parser = argparse.ArgumentParser(description="ArnoldC motivational quote generator")
    parser.add_argument("--name", default="developer")
    parser.add_argument("--count", type=int, default=3)
    args = parser.parse_args()

    for index in range(max(1, args.count)):
        quote = QUOTES[index % len(QUOTES)]
        print(f"{args.name.upper()}: {quote}")


if __name__ == "__main__":
    main()


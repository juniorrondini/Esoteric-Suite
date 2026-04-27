"""Whitespace-based reversible password obfuscation."""

from __future__ import annotations

import argparse
from pathlib import Path


SPACE = " "
TAB = "\t"
LINE = "\n"
DEFAULT_OUTPUT = Path("vault.ws")


def encode_text(secret: str) -> str:
    rows = []
    for byte in secret.encode("utf-8"):
        bits = f"{byte:08b}"
        rows.append("".join(TAB if bit == "1" else SPACE for bit in bits))
    return LINE.join(rows) + LINE


def decode_text(payload: str) -> str:
    bytes_out = bytearray()
    for line_number, row in enumerate(payload.splitlines(), start=1):
        if not row:
            continue
        invalid = set(row) - {SPACE, TAB}
        if invalid:
            raise ValueError(f"Invalid non-whitespace data on line {line_number}")
        if len(row) != 8:
            raise ValueError(f"Line {line_number} must contain exactly 8 spaces/tabs")
        bits = "".join("1" if char == TAB else "0" for char in row)
        bytes_out.append(int(bits, 2))
    return bytes_out.decode("utf-8")


def encode(secret: str, output: Path) -> None:
    output.write_text(encode_text(secret), encoding="utf-8", newline="")
    print(f"Encoded to {output}")


def decode(path: Path) -> None:
    print(decode_text(path.read_text(encoding="utf-8")))


def main() -> None:
    parser = argparse.ArgumentParser(description="Whitespace Password Vault")
    subparsers = parser.add_subparsers(dest="command", required=True)

    encode_parser = subparsers.add_parser("encode", help="Encode a password")
    encode_parser.add_argument("secret")
    encode_parser.add_argument("-o", "--output", type=Path, default=DEFAULT_OUTPUT)

    decode_parser = subparsers.add_parser("decode", help="Decode a .ws file")
    decode_parser.add_argument("file", type=Path)

    args = parser.parse_args()

    if args.command == "encode":
        encode(args.secret, args.output)
    elif args.command == "decode":
        decode(args.file)


if __name__ == "__main__":
    main()


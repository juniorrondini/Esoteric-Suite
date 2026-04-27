"""Smoke runner for the Brainfuck API programs."""

from __future__ import annotations

from pathlib import Path

from brainfuck import run


ROOT = Path(__file__).resolve().parent


def main() -> None:
    routes = {
        "/health": ROOT / "programs" / "health.bf",
        "/hello": ROOT / "programs" / "hello.bf",
        "/version": ROOT / "programs" / "version.bf",
    }
    for route, program in routes.items():
        print(f"{route} -> {run(program.read_text(encoding='utf-8'))}")


if __name__ == "__main__":
    main()


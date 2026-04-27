"""Smoke runner for the LOLCODE todo CLI."""

from __future__ import annotations

import os
import subprocess
import sys
import tempfile
from pathlib import Path


ROOT = Path(__file__).resolve().parent
TODO = ROOT / "todo.py"


def call(*args: str, env: dict[str, str]) -> None:
    subprocess.run([sys.executable, str(TODO), *args], env=env, check=True)


def main() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        env = os.environ.copy()
        env["LOLCODE_TODO_FILE"] = str(Path(tmp) / "todo.json")
        call("add", "Learn Brainfuck", env=env)
        call("list", env=env)
        call("done", "1", env=env)
        call("remove", "1", env=env)


if __name__ == "__main__":
    main()


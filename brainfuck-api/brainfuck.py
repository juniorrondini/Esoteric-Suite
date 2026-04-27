"""Small Brainfuck interpreter used by the HTTP wrapper."""

from __future__ import annotations

from dataclasses import dataclass


COMMANDS = set("><+-.,[]")


class BrainfuckError(RuntimeError):
    """Raised when a Brainfuck program cannot be executed."""


@dataclass
class Program:
    code: str

    def __post_init__(self) -> None:
        self.code = "".join(char for char in self.code if char in COMMANDS)
        self.jumps = self._build_jump_table()

    def _build_jump_table(self) -> dict[int, int]:
        stack: list[int] = []
        jumps: dict[int, int] = {}

        for index, char in enumerate(self.code):
            if char == "[":
                stack.append(index)
            elif char == "]":
                if not stack:
                    raise BrainfuckError(f"Unmatched closing bracket at {index}")
                start = stack.pop()
                jumps[start] = index
                jumps[index] = start

        if stack:
            raise BrainfuckError(f"Unmatched opening bracket at {stack[-1]}")

        return jumps

    def run(self, input_text: str = "", cell_count: int = 30_000) -> str:
        tape = [0] * cell_count
        pointer = 0
        instruction = 0
        input_pointer = 0
        output: list[str] = []

        while instruction < len(self.code):
            command = self.code[instruction]

            if command == ">":
                pointer += 1
                if pointer == cell_count:
                    raise BrainfuckError("Pointer moved beyond tape")
            elif command == "<":
                pointer -= 1
                if pointer < 0:
                    raise BrainfuckError("Pointer moved before tape")
            elif command == "+":
                tape[pointer] = (tape[pointer] + 1) % 256
            elif command == "-":
                tape[pointer] = (tape[pointer] - 1) % 256
            elif command == ".":
                output.append(chr(tape[pointer]))
            elif command == ",":
                if input_pointer < len(input_text):
                    tape[pointer] = ord(input_text[input_pointer])
                    input_pointer += 1
                else:
                    tape[pointer] = 0
            elif command == "[" and tape[pointer] == 0:
                instruction = self.jumps[instruction]
            elif command == "]" and tape[pointer] != 0:
                instruction = self.jumps[instruction]

            instruction += 1

        return "".join(output)


def run(code: str, input_text: str = "") -> str:
    return Program(code).run(input_text)


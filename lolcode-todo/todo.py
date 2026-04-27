"""Portable runner for the LOLCODE todo app."""

from __future__ import annotations

import argparse
import json
import os
from dataclasses import dataclass
from pathlib import Path


STORE = Path(os.environ.get("LOLCODE_TODO_FILE", ".lolcode_todo.json"))


@dataclass
class Task:
    text: str
    done: bool = False

    @classmethod
    def from_dict(cls, data: dict[str, object]) -> "Task":
        return cls(text=str(data["text"]), done=bool(data.get("done", False)))

    def to_dict(self) -> dict[str, object]:
        return {"text": self.text, "done": self.done}


def load_tasks() -> list[Task]:
    if not STORE.exists():
        return []
    with STORE.open("r", encoding="utf-8") as file:
        raw = json.load(file)
    return [Task.from_dict(item) for item in raw]


def save_tasks(tasks: list[Task]) -> None:
    with STORE.open("w", encoding="utf-8") as file:
        json.dump([task.to_dict() for task in tasks], file, indent=2)
        file.write("\n")


def parse_index(value: str, tasks: list[Task]) -> int:
    try:
        index = int(value)
    except ValueError as exc:
        raise SystemExit("Index must be a number") from exc

    if index < 1 or index > len(tasks):
        raise SystemExit(f"Index must be between 1 and {len(tasks)}")

    return index - 1


def add(task_text: str) -> None:
    tasks = load_tasks()
    tasks.append(Task(task_text))
    save_tasks(tasks)
    print("Added successfully")


def list_tasks() -> None:
    tasks = load_tasks()
    if not tasks:
        print("No tasks yet")
        return

    for index, task in enumerate(tasks, start=1):
        marker = "x" if task.done else " "
        print(f"{index}. [{marker}] {task.text}")


def done(index_value: str) -> None:
    tasks = load_tasks()
    index = parse_index(index_value, tasks)
    tasks[index].done = True
    save_tasks(tasks)
    print("Marked as done")


def remove(index_value: str) -> None:
    tasks = load_tasks()
    index = parse_index(index_value, tasks)
    removed = tasks.pop(index)
    save_tasks(tasks)
    print(f"Removed: {removed.text}")


def main() -> None:
    parser = argparse.ArgumentParser(description="LOLCODE Todo App")
    subparsers = parser.add_subparsers(dest="command", required=True)

    add_parser = subparsers.add_parser("add", help="Add a task")
    add_parser.add_argument("task")

    subparsers.add_parser("list", help="List tasks")

    done_parser = subparsers.add_parser("done", help="Mark a task as done")
    done_parser.add_argument("index")

    remove_parser = subparsers.add_parser("remove", help="Remove a task")
    remove_parser.add_argument("index")

    args = parser.parse_args()

    if args.command == "add":
        add(args.task)
    elif args.command == "list":
        list_tasks()
    elif args.command == "done":
        done(args.index)
    elif args.command == "remove":
        remove(args.index)


if __name__ == "__main__":
    main()


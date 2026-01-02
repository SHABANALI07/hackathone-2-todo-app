"""Todo App - Command line interface for managing tasks.

A simple todo application with in-memory storage.
Run this file to start the application.
"""

import sys
import shlex

# Support both module execution and direct execution
try:
    from .todo import (
        add_task, list_tasks, delete_task, update_task,
        complete_task, get_task, save_tasks, load_tasks
    )
except ImportError:
    from todo import (
        add_task, list_tasks, delete_task, update_task,
        complete_task, get_task, save_tasks, load_tasks
    )


def parse_args(line: str) -> list[str]:
    """Parse command line arguments, handling quoted strings.

    Args:
        line: The command line to parse

    Returns:
        List of arguments with quotes stripped
    """
    try:
        return shlex.split(line)
    except ValueError:
        # Fallback to simple split if shlex fails
        return line.strip().split()


def parse_add(args: list[str]) -> tuple[str, str] | None:
    """Parse add command arguments.

    Args:
        args: List of arguments after 'add' command

    Returns:
        Tuple of (title, description) or None if invalid
    """
    if not args:
        print("Error: Title is required!")
        return None

    title = args[0]
    description = " ".join(args[1:]) if len(args) > 1 else ""

    return title, description


def parse_update(args: list[str]) -> tuple[int, str, str] | None:
    """Parse update command arguments.

    Args:
        args: List of arguments after 'update' command

    Returns:
        Tuple of (task_id, new_title, new_description) or None if invalid
    """
    if len(args) < 3:
        print("Usage: update <id> \"New Title\" \"New Description\"")
        return None

    try:
        task_id = int(args[0])
    except ValueError:
        print("Error: Task ID must be a number")
        return None

    new_title = args[1]
    new_description = " ".join(args[2:])

    return task_id, new_title, new_description


def print_tasks(task_list: list) -> None:
    """Print all tasks in a formatted way.

    Args:
        task_list: List of Task objects
    """
    if not task_list:
        print("No tasks found.")
        return

    print("\nTasks:")
    print("-" * 60)
    for task in task_list:
        status_marker = "[X]" if task.status == "Completed" else "[ ]"
        print(f"{task.id}. {status_marker} {task.title}")
        print(f"   {task.description}")
        print(f"   Status: {task.status}")
        print("-" * 60)


def handle_command(line: str) -> bool:
    """Process a single command.

    Args:
        line: The command line to process

    Returns:
        True if should continue, False to exit
    """
    parts = parse_args(line)
    if not parts:
        return True

    command = parts[0].lower()
    args = parts[1:]

    match command:
        case "add":
            result = parse_add(args)
            if result:
                title, description = result
                task = add_task(title, description)
                print(f"Task added successfully (ID: {task.id})")

        case "list":
            task_list = list_tasks()
            print_tasks(task_list)

        case "delete":
            if len(args) < 1:
                print("Usage: delete <id>")
                return True
            try:
                task_id = int(args[0])
            except ValueError:
                print("Error: Task ID must be a number")
                return True

            if delete_task(task_id):
                print(f"Task {task_id} deleted.")
            else:
                print(f"Task {task_id} not found.")

        case "update":
            result = parse_update(args)
            if result:
                task_id, new_title, new_description = result
                if update_task(task_id, new_title, new_description):
                    print(f"Task {task_id} updated.")
                else:
                    print(f"Task {task_id} not found.")

        case "complete":
            if len(args) < 1:
                print("Usage: complete <id>")
                return True
            try:
                task_id = int(args[0])
            except ValueError:
                print("Error: Task ID must be a number")
                return True

            if complete_task(task_id):
                print(f"Task {task_id} marked as completed.")
            else:
                print(f"Task {task_id} not found.")

        case "exit" | "quit":
            print("Goodbye!")
            return False

        case "save":
            if save_tasks():
                print("Tasks saved to tasks.ini")
            else:
                print("Failed to save tasks.")

        case "load":
            if load_tasks():
                print(f"Tasks loaded from tasks.ini ({len(list_tasks())} tasks)")
            else:
                print("No saved tasks found.")

        case _:
            print("Unknown command. Available commands:")
            print("  add \"Title\" \"Description\"")
            print("  list")
            print("  delete <id>")
            print("  update <id> \"New Title\" \"New Description\"")
            print("  complete <id>")
            print("  save")
            print("  load")
            print("  exit / quit")

    return True


def main() -> None:
    """Main entry point for the todo app."""
    print("Todo App - Simple Task Manager")
    print("Type 'help' for available commands, 'exit' to quit.")
    print("-" * 40)

    while True:
        try:
            line = input("\n> ").strip()
        except EOFError:
            print("\nGoodbye!")
            break
        except KeyboardInterrupt:
            print("\nGoodbye!")
            break

        if not handle_command(line):
            break


if __name__ == "__main__":
    main()

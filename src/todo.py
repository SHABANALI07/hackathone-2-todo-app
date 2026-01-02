"""Todo task management module.

Contains the Task class and all task-related functions.
Uses in-memory storage for simplicity.
"""


from dataclasses import dataclass
from typing import Literal


TaskStatus = Literal["Pending", "Completed"]


@dataclass
class Task:
    """Represents a single todo task.

    Attributes:
        id: Unique identifier for the task (starts from 1)
        title: Brief description of the task
        description: Detailed information about the task
        status: Current status of the task
    """
    id: int
    title: str
    description: str
    status: TaskStatus = "Pending"


# In-memory storage for tasks
tasks: list[Task] = []
next_id: int = 1


def add_task(title: str, description: str) -> Task:
    """Add a new task to the todo list.

    Args:
        title: Brief description of the task
        description: Detailed information about the task

    Returns:
        The created Task object
    """
    global next_id
    task = Task(id=next_id, title=title, description=description)
    next_id += 1
    tasks.append(task)
    return task


def list_tasks() -> list[Task]:
    """Return all tasks in the list.

    Returns:
        List of all tasks
    """
    return tasks


def delete_task(task_id: int) -> bool:
    """Delete a task by its ID.

    Args:
        task_id: The ID of the task to delete

    Returns:
        True if task was deleted, False if not found
    """
    global tasks
    for i, task in enumerate(tasks):
        if task.id == task_id:
            tasks.pop(i)
            return True
    return False


def update_task(task_id: int, new_title: str, new_description: str) -> bool:
    """Update a task's title and description.

    Args:
        task_id: The ID of the task to update
        new_title: New title for the task
        new_description: New description for the task

    Returns:
        True if task was updated, False if not found
    """
    for task in tasks:
        if task.id == task_id:
            task.title = new_title
            task.description = new_description
            return True
    return False


def complete_task(task_id: int) -> bool:
    """Mark a task as completed.

    Args:
        task_id: The ID of the task to complete

    Returns:
        True if task was completed, False if not found
    """
    for task in tasks:
        if task.id == task_id:
            task.status = "Completed"
            return True
    return False


def get_task(task_id: int) -> Task | None:
    """Get a task by its ID.

    Args:
        task_id: The ID of the task to get

    Returns:
        Task if found, None otherwise
    """
    for task in tasks:
        if task.id == task_id:
            return task
    return None


def save_tasks(filepath: str = "tasks.ini") -> bool:
    """Save all tasks to an INI file.

    Args:
        filepath: Path to the file to save to (default: tasks.ini)

    Returns:
        True on success, False on failure
    """
    global tasks, next_id
    try:
        with open(filepath, "w", encoding="utf-8") as f:
            # Save next_id in a special section
            f.write("[meta]\n")
            f.write(f"next_id = {next_id}\n")
            f.write("\n")

            # Save each task
            for task in tasks:
                f.write(f"[task_{task.id}]\n")
                f.write(f"title = {task.title}\n")
                f.write(f"description = {task.description}\n")
                f.write(f"status = {task.status}\n")
                f.write("\n")
        return True
    except OSError as e:
        print(f"Error saving tasks: {e}")
        return False


def load_tasks(filepath: str = "tasks.ini") -> bool:
    """Load tasks from an INI file.

    Args:
        filepath: Path to the file to load from (default: tasks.ini)

    Returns:
        True on success, False if file not found or corrupted
    """
    global tasks, next_id
    try:
        with open(filepath, "r", encoding="utf-8") as f:
            content = f.read()
    except FileNotFoundError:
        return False
    except OSError as e:
        print(f"Error loading tasks: {e}")
        return False

    # Parse INI-style file
    tasks.clear()
    current_task: dict[str, str] = {}
    next_id = 1

    for line in content.splitlines():
        line = line.strip()
        if not line:
            # Empty line - save completed task
            if "title" in current_task:
                title = current_task.get("title", "")
                description = current_task.get("description", "")
                status = current_task.get("status", "Pending")
                try:
                    task_id = int(current_task.get("id", "0"))
                except ValueError:
                    task_id = next_id
                tasks.append(Task(id=task_id, title=title, description=description, status=status))
                if task_id >= next_id:
                    next_id = task_id + 1
            current_task = {}
        elif line.startswith("[meta]"):
            # Meta section - handle next_id
            current_task = {"_meta": "true"}
        elif line.startswith("[task_") and line.endswith("]"):
            # New task section - extract ID
            task_id_str = line[6:-1]  # Extract number between [task_ and ]
            try:
                current_task = {"id": task_id_str}
            except ValueError:
                current_task = {"id": "0"}
        elif "=" in line:
            key, value = line.split("=", 1)
            key = key.strip()
            value = value.strip()
            if current_task.get("_meta") == "true" and key == "next_id":
                try:
                    next_id = int(value)
                except ValueError:
                    pass
            else:
                current_task[key] = value

    return True

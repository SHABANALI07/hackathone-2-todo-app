# Todo App Constitution - Phase I

## Core Values
- Simplicity first: Minimal code, easy to understand
- In-memory storage only (no files or database)
- User-friendly CLI commands
- Easy to extend for future phases

## Technical Rules
- Python 3.11+ (WSL mein already hai)
- No external dependencies (built-in modules only)
- Project structure:
  - src/main.py → entry point and command loop
  - src/todo.py → Task class and all functions
- Clean code: PEP8, type hints, docstrings
- Unique task IDs starting from 1
- Status: Pending or Completed

## Commands Format
- add "Title" "Description"
- list
- delete <id>
- update <id> "New Title" "New Description"
- complete <id>
- exit or quit



**Hackathon Submission – The Evolution of Todo**  
**Phase I Complete** | January 01, 2026

## Overview
A fully functional command-line Todo application built strictly using **Spec-Driven Development**.

- No manual coding – all features implemented via specifications and AI generation
- In-memory storage only (as required for Phase I)
- Clean, extensible Python code structure

## Features Implemented (Basic Level)
- `add "title" "description"` → Adds new task with auto-increment ID
- `list` → Displays all tasks with status indicators ([ ] pending, [x] completed)
- `complete <id>` → Toggles task completion status
- `update <id> "new title" "new description"` → Updates task details
- `delete <id>` → Removes task by ID
- `exit` or `quit` → Exit the app

## Technology Stack
- Python 3.12+
- Bonsai CLI + Claude (frontier models) for code generation
- SpecKit Plus for specification management
- No external dependencies

## Project Structure
hackathone-2-todo-app/
├── .specify/
│   └── memory/
│       └── constitution.md          ← Project constitution & principles
├── specs/
│   ├── 001-add-task/
│   ├── 002-list-tasks/
│   ├── 003-delete-task/
│   ├── 004-update-task/
│   └── 005-complete-task/           ← Detailed feature specifications
├── src/
│   ├── main.py                          ← Entry point & CLI loop
│   └── todo.py                          ← Task class & core logic
├── .claude/commands/                    ← Claude interaction history (proof of AI usage)
└── README.md                            ← This file


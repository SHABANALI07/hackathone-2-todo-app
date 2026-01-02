# Spec: Add Task Feature

## Goal
User naya task add kar sake title aur optional description ke saath.

## Command
add "Title" "Optional Description"

## Requirements
- Title mandatory, description optional
- Auto unique ID assign karo (1, 2, 3...)
- Default status: Pending
- In-memory list mein store karo
- Success message: "Task added successfully (ID: X)"

## Examples
> add "Buy milk" "For breakfast"
Task added successfully (ID: 1)

> add "Call mom"
Task added successfully (ID: 2)

## Edge Cases
- No title provided → Error: "Title is required!"
- Invalid quotes → Graceful handling

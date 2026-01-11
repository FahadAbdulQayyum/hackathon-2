# Implementation Plan: Phase 1 Todo In-Memory Console Application

**Branch**: `001-todo-cli-app` | **Date**: 2026-01-10 | **Spec**: `../spec.md`
**Input**: Feature specification from `specs/001-todo-cli-app/spec.md`

## Summary

This plan outlines the technical approach for implementing a command-line interface (CLI) application in Python for managing a simple, in-memory todo list. The application will be a single executable script, supporting `add`, `list`, `complete`, and `delete` commands as per the specification. All data will be stored in memory for the duration of the application's execution, with no external dependencies or data persistence.

## Technical Context

**Language/Version**: Python 3.x
**Primary Dependencies**: None (only standard Python libraries)
**Storage**: In-memory Python data structures (e.g., a dictionary and a counter)
**Testing**: `unittest` (Python standard library)
**Target Platform**: Any platform with a Python 3 interpreter
**Project Type**: Single project (a single script)
**Performance Goals**: Not applicable for this simple CLI application.
**Constraints**: Must be a single executable Python script. No external libraries are to be used.
**Scale/Scope**: Designed for single-user, session-based usage. Data is ephemeral.

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

The project constitution is currently a template. This plan adheres to general best practices such as simplicity (YAGNI), testability, and delivering a minimal viable product that strictly adheres to the specification. No violations are noted.

## Project Structure

### Documentation (this feature)

```text
specs/001-todo-cli-app/
├── plan.md              # This file
├── research.md          # Phase 0 output
├── data-model.md        # Phase 1 output
├── quickstart.md        # Phase 1 output
└── tasks.md             # Phase 2 output (created by /sp.tasks)
```

### Source Code (repository root)

```text
# Simplified single-project structure for a single-file CLI application
src/
└── todo_cli.py   # Main application logic

tests/
└── test_todo_cli.py # Unit tests for the application
```

**Structure Decision**: A minimal single-project structure is chosen. The core application logic will reside in a single Python file (`src/todo_cli.py`) to maintain simplicity as per the project constraints. Unit tests will be co-located in a `tests` directory.

## Data Flow & Command Parsing

1.  **Initialization**:
    -   A global dictionary will hold the todo items, keyed by their integer ID.
    -   A global integer counter will be used to generate new, unique auto-incrementing IDs.

2.  **Main Loop**:
    -   The script will enter a loop, waiting for user input from `stdin`.
    -   `sys.argv` will be used to read the command and its arguments from the command line when the script is first executed. A main loop will then read from standard input.

3.  **Command Parsing**:
    -   The input string will be split into a command (the first word) and its arguments.
    -   A series of `if/elif/else` statements or a dictionary mapping commands to functions will dispatch the command to the appropriate handler function (e.g., `handle_add`, `handle_list`).

4.  **Data Handling Functions**:
    -   `handle_add(title)`: Validates the title, creates a new todo dictionary, assigns a new ID from the counter, and adds it to the global todo dictionary.
    -   `handle_list()`: Iterates through the global todo dictionary and prints each formatted todo item to `stdout`.
    -   `handle_complete(todo_id)`: Validates the ID, finds the todo in the dictionary, and sets its `completed` status to `True`.
    -   `handle_delete(todo_id)`: Validates the ID and removes the item from the global todo dictionary.
    -   Error handling will be managed within each function, printing clear messages to `stderr` or `stdout` as appropriate.

## Complexity Tracking

No complexity tracking is required as no constitutional violations were identified.
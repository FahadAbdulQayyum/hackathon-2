# Implementation Plan: Phase 2 Todo Application

**Branch**: `001-todo-app-phase2` | **Date**: 2026-01-11 | **Spec**: [spec.md](./spec.md)
**Input**: Feature specification from `specs/001-todo-app-phase2/spec.md`

## Summary

This plan outlines the technical implementation for a command-line (CLI) todo application with a service-oriented architecture, now incorporating file-based JSON storage for persistence across sessions. The application will allow users to create, list, complete, and delete todo items. The architecture will enforce a strict separation of concerns between the CLI client, the business logic service, and the data repository, which will now manage JSON file I/O.

## Technical Context

**Language/Version**: Python 3.11
**Primary Dependencies**: None (standard library `json` module will be used)
**Storage**: File-based JSON storage (`todos.json`)
**Testing**: pytest
**Target Platform**: OS-agnostic Command-Line Interface
**Project Type**: Single project
**Performance Goals**: N/A for this simple CLI application.
**Constraints**: No external libraries beyond Python standard library, no traditional database, no web server.
**Scale/Scope**: A simple CLI application for a single user, managing a single JSON file.

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

-   **Architectural Principles**: The proposed architecture with Client, Service, and Repository layers directly adheres to this principle. The CLI will not contain business logic, and the repository will only handle CRUD operations.
-   **Responsibility Boundaries**: Validation logic will reside exclusively in the Service layer. The Repository will not validate input or enforce rules. The CLI will only translate user input and display results.
-   **Simplicity & Scope Control**: Adherence to the defined scope and avoidance of external libraries or frameworks is maintained. Persistence is now limited to simple file-based storage (JSON file) as per the amended constitution.

## Project Structure

### Documentation (this feature)

```text
specs/001-todo-app-phase2/
├── plan.md              # This file
├── research.md          # Phase 0 output
├── data-model.md        # Phase 1 output
├── quickstart.md        # Phase 1 output
├── contracts/           # Phase 1 output
│   ├── service.md
│   └── repository.md
└── tasks.md             # Phase 2 output (created by /sp.tasks)
```

### Source Code (repository root)

```text
src/
├── todo/
│   ├── __init__.py
│   ├── models.py
│   ├── repository.py    # Will handle JSON file I/O
│   ├── service.py
│   └── cli.py
└── main.py

tests/
├── integration/
└── unit/
```

**Structure Decision**: A single project structure is chosen as it is a simple, self-contained application. The source code will be organized into a `todo` package with modules for each component (models, repository, service, cli).

## Component Responsibilities and Interactions

### 1. CLI Client (`cli.py`)
-   **Responsibilities**:
    -   Parse command-line arguments (e.g., `create`, `list`).
    -   Interact with the `TodoService` to execute user commands.
    -   Display output (todo lists, success messages, error messages) to the user.
    -   Contains no business logic.
-   **Interactions**:
    -   Calls methods on the `TodoService` (e.g., `service.create_todo(title)`).

### 2. Todo Service (`service.py`)
-   **Responsibilities**:
    -   Contains all business logic and rules.
    -   Validates input (e.g., non-empty title).
    -   Manages the lifecycle of todo items.
    -   Acts as the single source of truth for business rules.
-   **Interactions**:
    -   Called by the `CLI Client`.
    -   Calls methods on the `TodoRepository` to persist data (e.g., `repository.create(todo)`).

### 3. Todo Repository (`repository.py`)
-   **Responsibilities**:
    -   Manages the file-based JSON storage of todo items.
    -   Handles loading todos from `todos.json` on initialization.
    -   Handles saving todos to `todos.json` after any modification.
    -   Provides simple CRUD (Create, Read, Update, Delete) operations.
    -   Contains no business logic or validation.
-   **Interactions**:
    -   Called by the `TodoService`.

### Boundaries and Constraints
-   The `CLI Client` MUST NOT access the `TodoRepository` directly. All data access must go through the `TodoService`.
-   The `TodoRepository` MUST NOT perform any validation or contain any business logic.
-   The `TodoService` is the single point of contact for the `CLI Client` and the only component that can interact with the `TodoRepository`.
-   Data persistence is achieved via reading/writing a JSON file, adhering to the updated constitution.

## Complexity Tracking

No violations to the constitution that require justification.
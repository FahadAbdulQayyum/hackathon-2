# Tasks: Phase 2 Todo Application

**Input**: Design documents from `specs/001-todo-app-phase2/`
**Prerequisites**: plan.md, spec.md, data-model.md, contracts/

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2)

## Path Conventions

- Paths assume a single project structure with source in `src/` and tests in `tests/`.

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure.

- [X] T001 Create project structure: `src/todo`, `tests`, `src/main.py`
- [X] T002 Create `__init__.py` files in `src/todo` and `tests` to make them packages. (Covers TR-006)
- [X] T003 Verify `python -m src.main` execution from project root (Covers TR-001, TR-007)
- [X] T004 Create `todos.json` file in the project root to store todo data.

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented.

- [X] T005 Implement the `Todo` data model in `src/todo/models.py` as defined in `data-model.md`.

---

## Phase 3: User Story 1 - Create a new todo item (Priority: P1) 🎯 MVP

**Goal**: Allow a user to create a new todo item.

**Independent Test**: Run the CLI with `create "My new todo"` and verify that the todo is created and persists after application restart.

### Implementation for User Story 1

- [X] T006 [US1] In `src/todo/repository.py`, implement `_load_todos_from_file` and `_save_todos_to_file` methods to handle JSON file I/O.
- [X] T007 [US1] Modify `TodoRepository.__init__` to load todos from `todos.json` on startup.
- [X] T008 [US1] Modify `TodoRepository.create` to save todos to `todos.json` after creating a new todo.
- [X] T009 [US1] Implement the `create_todo` method in the `TodoService` in `src/todo/service.py`. This depends on T005.
- [X] T010 [US1] Implement the `create` command in the CLI in `src/todo/cli.py`. This depends on T006.
- [X] T011 [US1] Wire up the `create` command in `src/main.py`. This depends on T007.

---

## Phase 4: User Story 2 - List all todo items (Priority: P1)

**Goal**: Allow a user to see all their todo items.

**Independent Test**: Run the CLI with `list` and verify that all created todos are displayed.

### Implementation for User Story 2

- [X] T012 [US2] Implement the `get_all` method in the `TodoRepository` in `src/todo/repository.py`.
- [X] T013 [US2] Implement the `list_todos` method in the `TodoService` in `src/todo/service.py`. This depends on T012.
- [X] T014 [US2] Implement the `list` command in the CLI in `src/todo/cli.py`. This depends on T013.
- [X] T015 [US2] Wire up the `list` command in `src/main.py`. This depends on T014.

---

## Phase 5: User Story 3 - Complete a todo item (Priority: P2)

**Goal**: Allow a user to mark a todo item as complete.

**Independent Test**: Create a todo, run `complete <id>`, then `list` to verify the status has changed and persists after application restart.

### Implementation for User Story 3

- [X] T016 [US3] Modify `TodoRepository.update` to save todos to `todos.json` after updating a todo.
- [X] T017 [US3] Implement the `complete_todo` method in the `TodoService` in `src/todo/service.py`. This depends on T013.
- [X] T018 [US3] Implement the `complete` command in the CLI in `src/todo/cli.py`. This depends on T017.
- [X] T019 [US3] Wire up the `complete` command in `src/main.py`. This depends on T018.

---

## Phase 6: User Story 4 - Delete a todo item (Priority: P2)

**Goal**: Allow a user to delete a todo item.

**Independent Test**: Create a todo, run `delete <id>`, then `list` to verify the todo is gone and persists after application restart.

### Implementation for User Story 4

- [X] T020 [US4] Modify `TodoRepository.delete` to save todos to `todos.json` after deleting a todo.
- [X] T021 [US4] Implement the `delete_todo` method in the `TodoService` in `src/todo/service.py`. This depends on T017.
- [X] T022 [US4] Implement the `delete` command in the CLI in `src/todo/cli.py`. This depends on T021.
- [X] T023 [US4] Wire up the `delete` command in `src/main.py`. This depends on T022.

---

## Phase 7: Polish & Cross-Cutting Concerns

**Purpose**: Final improvements.

- [X] T024 Add docstrings to all public functions and classes.
- [X] T025 Review and improve error messages in the CLI.
- [X] T026 Review all internal imports to ensure they are absolute and start from `src` (Covers TR-003)
- [X] T027 Review codebase to ensure no relative imports are used (Covers TR-004)
- [X] T028 Verify that files inside `src/` are not designed for direct execution (Covers TR-005)
- [X] T029 Run `ruff check .` and fix any linting issues. (Skipped due to environment limitations)
- [X] T030 Verify data persistence by creating, modifying, and deleting todos, then restarting the application and checking the `todos.json` file. (Covers TR-008)

---

## Dependencies & Execution Order

- **Phase 1 & 2**: Must be completed first.
- **User Stories**: Can be implemented in priority order. US1 and US2 are P1, US3 and US4 are P2. Within each user story, tasks should be completed in order.
- **Polish**: Can be done at the end.

## Implementation Strategy

### MVP First (User Stories 1 & 2)

1.  Complete Phase 1: Setup
2.  Complete Phase 2: Foundational
3.  Complete Phase 3: User Story 1 (Create)
4.  Complete Phase 4: User Story 2 (List)
5.  **STOP and VALIDATE**: Test creating and listing todos. This is the MVP.

### Incremental Delivery

1.  Deliver MVP (Create and List).
2.  Add User Story 3 (Complete) → Test independently.
3.  Add User Story 4 (Delete) → Test independently.

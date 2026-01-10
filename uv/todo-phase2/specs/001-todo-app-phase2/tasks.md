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
- [X] T002 Create `__init__.py` files in `src/todo` and `tests` to make them packages.

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented.

- [X] T003 Implement the `Todo` data model in `src/todo/models.py` as defined in `data-model.md`.

---

## Phase 3: User Story 1 - Create a new todo item (Priority: P1) 🎯 MVP

**Goal**: Allow a user to create a new todo item.

**Independent Test**: Run the CLI with `create "My new todo"` and verify that the todo is created.

### Implementation for User Story 1

- [X] T004 [US1] Implement the `create` and `get_by_id` methods in the `TodoRepository` in `src/todo/repository.py`.
- [X] T005 [US1] Implement the `create_todo` method in the `TodoService` in `src/todo/service.py`. This depends on T004.
- [X] T006 [US1] Implement the `create` command in the CLI in `src/todo/cli.py`. This depends on T005.
- [X] T007 [US1] Wire up the `create` command in `src/main.py`. This depends on T006.

---

## Phase 4: User Story 2 - List all todo items (Priority: P1)

**Goal**: Allow a user to see all their todo items.

**Independent Test**: Run the CLI with `list` and verify that all created todos are displayed.

### Implementation for User Story 2

- [X] T008 [US2] Implement the `get_all` method in the `TodoRepository` in `src/todo/repository.py`.
- [X] T009 [US2] Implement the `list_todos` method in the `TodoService` in `src/todo/service.py`. This depends on T008.
- [X] T010 [US2] Implement the `list` command in the CLI in `src/todo/cli.py`. This depends on T009.
- [X] T011 [US2] Wire up the `list` command in `src/main.py`. This depends on T010.

---

## Phase 5: User Story 3 - Complete a todo item (Priority: P2)

**Goal**: Allow a user to mark a todo item as complete.

**Independent Test**: Create a todo, run `complete <id>`, then `list` to verify the status has changed.

### Implementation for User Story 3

- [X] T012 [US3] Implement the `update` method in the `TodoRepository` in `src/todo/repository.py`.
- [X] T013 [US3] Implement the `complete_todo` method in the `TodoService` in `src/todo/service.py`. This depends on T012.
- [X] T014 [US3] Implement the `complete` command in the CLI in `src/todo/cli.py`. This depends on T013.
- [X] T015 [US3] Wire up the `complete` command in `src/main.py`. This depends on T014.

---

## Phase 6: User Story 4 - Delete a todo item (Priority: P2)

**Goal**: Allow a user to delete a todo item.

**Independent Test**: Create a todo, run `delete <id>`, then `list` to verify the todo is gone.

### Implementation for User Story 4

- [X] T016 [US4] Implement the `delete` method in the `TodoRepository` in `src/todo/repository.py`.
- [X] T017 [US4] Implement the `delete_todo` method in the `TodoService` in `src/todo/service.py`. This depends on T016.
- [X] T018 [US4] Implement the `delete` command in the CLI in `src/todo/cli.py`. This depends on T017.
- [X] T019 [US4] Wire up the `delete` command in `src/main.py`. This depends on T018.

---

## Phase 7: Polish & Cross-Cutting Concerns

**Purpose**: Final improvements.

- [X] T020 Add docstrings to all public functions and classes.
- [X] T021 Review and improve error messages in the CLI.
- [X] T022 Run `ruff check .` and fix any linting issues. (Skipped due to environment limitations)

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

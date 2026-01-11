# Tasks: Phase 1 Todo In-Memory Console Application

**Input**: Design documents from `specs/001-todo-cli-app/`
**Prerequisites**: plan.md, spec.md, data-model.md

**Tests**: Test tasks are included as per the implementation plan, which specifies using Python's `unittest` library.

**Organization**: Tasks are grouped by user story (from `spec.md`) to enable independent, test-driven implementation.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- File paths are relative to the repository root.

---

## Phase 1: Setup

**Purpose**: Project initialization and basic file structure.

- [x] T001 Create the source directory `src/`
- [x] T002 Create the test directory `tests/`
- [x] T003 Create the main application file `src/todo_cli.py`
- [x] T004 Create the main test file `tests/test_todo_cli.py`

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that must be complete before user stories can be implemented.

- [x] T005 In `src/todo_cli.py`, set up the main application entry point (`if __name__ == "__main__":`).
- [x] T006 In `src/todo_cli.py`, define the in-memory data stores: a dictionary for todos and an integer for the ID counter.
- [x] T007 In `src/todo_cli.py`, implement the main command processing loop that reads from `sys.argv` and calls placeholder functions for commands.
- [x] T008 In `tests/test_todo_cli.py`, set up the basic test class structure using the `unittest` module, including a `setUp` method to reset the in-memory store before each test.

---

## Phase 3: User Story 1 - Add and View Todos (Priority: P1) 🎯 MVP

**Goal**: Allows a user to add new tasks and see all the tasks they have added.
**Independent Test**: Run `python todo_cli.py add "New Task"`, then run `python todo_cli.py list` and verify the "New Task" appears in the output.

### Tests for User Story 1 ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [x] T009 [US1] In `tests/test_todo_cli.py`, write a test case for successfully adding a new todo.
- [x] T010 [US1] In `tests/test_todo_cli.py`, write a test case for listing multiple todos and verifying the output.
- [x] T011 [US1] In `tests/test_todo_cli.py`, write a test case to ensure adding a todo with an empty title is rejected.
- [x] T012 [US1] In `tests/test_todo_cli.py`, write a test case for listing todos when the list is empty.

### Implementation for User Story 1

- [x] T013 [US1] In `src/todo_cli.py`, implement the `add <title>` command logic.
- [x] T014 [US1] In `src/todo_cli.py`, implement the `list` command logic, including formatting the output.

---

## Phase 4: User Story 2 - Mark Todos as Complete (Priority: P2)

**Goal**: Allows a user to mark a task as completed.
**Independent Test**: `add` a task, `complete` it using its ID, then `list` and verify the status has changed to 'completed'.

### Tests for User Story 2 ⚠️

- [x] T015 [US2] In `tests/test_todo_cli.py`, write a test case for successfully marking a todo as complete.
- [x] T016 [US2] In `tests/test_todo_cli.py`, write a test case for attempting to complete a todo with a non-existent ID, expecting an error.

### Implementation for User Story 2

- [x] T017 [US2] In `src/todo_cli.py`, implement the `complete <id>` command logic.

---

## Phase 5: User Story 3 - Delete Todos (Priority: P3)

**Goal**: Allows a user to remove a task from their list.
**Independent Test**: `add` a task, `delete` it using its ID, then `list` and verify the task is no longer present.

### Tests for User Story 3 ⚠️

- [x] T018 [US3] In `tests/test_todo_cli.py`, write a test case for successfully deleting a todo.
- [x] T019 [US3] In `tests/test_todo_cli.py`, write a test case for attempting to delete a todo with a non-existent ID, expecting an error.

### Implementation for User Story 3

- [x] T020 [US3] In `src/todo_cli.py`, implement the `delete <id>` command logic.

---

## Phase 6: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories and overall usability.

- [x] T021 [P] In `tests/test_todo_cli.py`, write test cases for providing invalid command arguments (e.g., non-integer IDs).
- [x] T022 [P] In `src/todo_cli.py`, add error handling for invalid ID formats in complete and delete commands.
- [x] T023 In `src/todo_cli.py`, add handling for unknown commands, printing a helpful message.
- [x] T024 [P] Add file-level and function-level docstrings to `src/todo_cli.py` and `tests/test_todo_cli.py`.
- [x] T025 In `quickstart.md`, review and finalize the usage examples to ensure they are accurate.

---

## Dependencies & Execution Order

- **Phase 1 (Setup)** must be completed first.
- **Phase 2 (Foundational)** depends on Phase 1 and blocks all user stories.
- **User Stories (Phases 3-5)** can begin after Phase 2 is complete. They are best implemented sequentially (P1 -> P2 -> P3) as they build on each other.
- **Phase 6 (Polish)** can be done after all user stories are implemented.

## Implementation Strategy

### MVP First (User Story 1 Only)

1.  Complete Phase 1 & 2.
2.  Complete all tasks in Phase 3 for User Story 1.
3.  At this point, the application provides its core value: adding and listing tasks. It can be demonstrated or deployed as an initial MVP.

### Incremental Delivery

1.  Complete MVP (Phase 3).
2.  Implement Phase 4 (User Story 2). The application now supports completing tasks.
3.  Implement Phase 5 (User Story 3). The application now supports deleting tasks.
4.  Complete Phase 6 for a polished final product.

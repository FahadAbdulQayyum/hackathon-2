# Tasks: Event-Driven Todo Application

**Input**: Design documents from `specs/001-event-driven-todo-app/`
**Prerequisites**: plan.md, spec.md, data-model.md, contracts/

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel
- **[Story]**: Which user story this task belongs to (e.g., US1, US2)

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Create the project structure.

- [X] T001 Create the directory structure in `src/` as per `plan.md`.
- [X] T002 Create empty `__init__.py` files in each `src/` subdirectory.

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Implement the core event-driven infrastructure.

- [X] T003 [P] Define Command and Event base classes in `src/commands/__init__.py` and `src/events/__init__.py`.
- [X] T004 Implement the in-memory Event Bus in `src/bus/__init__.py`. It should support `publish` and `subscribe` methods.
- [X] T005 Define the `Todo` data model in `src/models/__init__.py`.

---

## Phase 3: User Story 1 - Create a new Todo (Priority: P1) 🎯 MVP

**Goal**: Allow a user to create a new todo item.

**Independent Test**: A user can issue a "create" command and see the new todo in the output list.

### Implementation for User Story 1

- [X] T006 [US1] Define the `CreateTodo` command in `src/commands/__init__.py`.
- [X] T007 [US1] Define the `TodoCreated` event in `src/events/__init__.py`.
- [X] T008 [US1] Implement the `create_todo` command handler in `src/handlers/__init__.py`. This handler validates the command and publishes a `TodoCreated` event.
- [X] T009 [US1] Implement the `Todo` aggregate logic to apply the `TodoCreated` event, adding the new todo to its internal state.
- [X] T010 [US1] Implement the Read Model in `src/read_models/__init__.py` to subscribe to `TodoCreated` events and update its own queryable view.

---

## Phase 4: User Story 2 - Complete a Todo (Priority: P2)

**Goal**: Allow a user to mark a todo item as complete.

**Independent Test**: A user can issue a "complete" command and see the todo's status change to "completed" in the output list.

### Implementation for User Story 2

- [X] T011 [US2] Define the `CompleteTodo` command in `src/commands/__init__.py`.
- [X] T012 [US2] Define the `TodoCompleted` event in `src/events/__init__.py`.
- [X] T013 [US2] Implement the `complete_todo` command handler in `src/handlers/__init__.py`. This handler validates the command and publishes a `TodoCompleted` event.
- [X] T014 [US2] Update the `Todo` aggregate to apply the `TodoCompleted` event, modifying the state of the relevant todo.
- [X] T015 [US2] Update the Read Model in `src/read_models/__init__.py` to subscribe to `TodoCompleted` events and update its view.

---

## Phase 5: User Story 3 - Delete a Todo (Priority: P3)

**Goal**: Allow a user to delete a todo item.

**Independent Test**: A user can issue a "delete" command and the todo will no longer appear in the output list.

### Implementation for User Story 3

- [X] T016 [US3] Define the `DeleteTodo` command in `src/commands/__init__.py`.
- [X] T017 [US3] Define the `TodoDeleted` event in `src/events/__init__.py`.
- [X] T018 [US3] Implement the `delete_todo` command handler in `src/handlers/__init__.py`. This handler validates the command and publishes a `TodoDeleted` event.
- [X] T019 [US3] Update the `Todo` aggregate to apply the `TodoDeleted` event, removing the todo from its state.
- [X] T020 [US3] Update the Read Model in `src/read_models/__init__.py` to subscribe to `TodoDeleted` events and update its view.

---

## Phase 6: Polish & Cross-Cutting Concerns

**Purpose**: Final integration and CLI implementation.

- [X] T021 Implement the main CLI loop in `src/main.py`. This will involve parsing user input, dispatching commands, and printing the view from the Read Model.
- [X] T022 Wire up all components in `src/main.py`: instantiate the Event Bus, Command Handlers, and Read Model, and register subscriptions.

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: Must be completed first.
- **Foundational (Phase 2)**: Depends on Setup.
- **User Stories (Phases 3-5)**: Depend on Foundational. The stories can be implemented in parallel after Phase 2 is complete.
- **Polish (Phase 6)**: Depends on all user stories being complete.

### Implementation Strategy

The recommended strategy is to implement the phases in order. Within the user story phases, each story can be developed and tested independently, though they share the core infrastructure.

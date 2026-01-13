---

description: "Task list for the Platform-Style Operational Capabilities feature."
---

# Tasks: Platform-Style Operational Capabilities

**Input**: Design documents from `specs/001-platform-operations/`
**Prerequisites**: plan.md, spec.md

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1)
- Include exact file paths in descriptions

## Path Conventions

- Paths assume a single project structure with `src/` at the root.

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Create the new directory structures required for this feature.

- [ ] T001 [P] Create directory for platform services in `src/platform/`
- [ ] T002 [P] Create directory for shared interfaces in `src/shared_interfaces/`
- [ ] T003 [P] Create directory for platform unit tests in `tests/unit/platform/`
- [ ] T004 [P] Create directory for integration tests in `tests/integration/`
- [ ] T005 [P] Create an empty `config.ini` file in the root directory for the configuration provider.

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Define the abstract interfaces that decouple the core application from the platform.

- [ ] T006 [P] Implement the `IConfigurationProvider` abstract base class in `src/shared_interfaces/configuration.py`
- [ ] T007 [P] Implement the `ISecretsProvider` abstract base class in `src/shared_interfaces/secrets.py`
- [ ] T008 [P] Implement the `IScheduler` abstract base class in `src/shared_interfaces/scheduler.py`
- [ ] T009 Add `__init__.py` to `src/`, `src/platform/`, `src/shared_interfaces/` to ensure they are treated as packages.

**Checkpoint**: Core interfaces are defined. Platform and core logic can now be built independently against these contracts.

---

## Phase 3: User Story 1 - Automated Cleanup (Priority: P1) 🎯 MVP

**Goal**: A scheduled task automatically cleans up completed Todos at a configured interval.

**Independent Test**: Run the application, add several Todos, mark some as complete, wait for the configured cleanup interval to pass, and then verify (e.g., via a "list" command) that only the completed Todos have been removed.

### Tests for User Story 1 (TDD) ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [ ] T010 [US1] Write a failing integration test in `tests/integration/test_cleanup_feature.py`. This test should:
    1. Bootstrap the application with mocked platform services.
    2. Add and complete several Todos.
    3. Manually trigger the 'cleanup' command.
    4. Assert that completed Todos are gone and active ones remain.
- [ ] T011 [P] [US1] Write failing unit tests for the Configuration Provider in `tests/unit/platform/test_configuration.py`. Test that it correctly reads values from `config.ini`.
- [ ] T012 [P] [US1] Write failing unit tests for the Scheduler in `tests/unit/platform/test_scheduler.py`. Test that it calls a mocked command handler after a time delay.

### Implementation for User Story 1

- [ ] T013 [P] [US1] Implement the `ConfigurationProvider` in `src/platform/configuration.py` to read from `config.ini`. This should make the tests in T011 pass.
- [ ] T014 [US1] Implement a mock `CommandHandler` inside the scheduler unit test (T012) and then implement the `Scheduler` in `src/platform/scheduler.py`. This should make the tests in T012 pass.
- [ ] T015 [US1] Implement the `cleanup_completed_todos` command in the core application (e.g., `src/app/commands.py`).
- [ ] T016 [US1] Create the application entry point in `src/main.py`. This script will:
    1. Instantiate the `ConfigurationProvider`, `SecretsProvider`, and `Scheduler`.
    2. Instantiate the core application's services and command handler.
    3. Inject the platform services into the core application components that need them.
    4. Schedule the `cleanup_completed_todos` command using the scheduler.
    5. Start the scheduler and the application's main loop.
- [ ] T017 [US1] Update the integration test in `tests/integration/test_cleanup_feature.py` to use the real `main.py` entry point with a test-specific `config.ini`. Ensure the full, end-to-end test passes.

**Checkpoint**: At this point, the automated cleanup feature should be fully functional and testable.

---

## Phase 4: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple components.

- [ ] T018 [P] Add structured logging to the platform services in `src/platform/`.
- [ ] T019 Ensure the scheduler thread shuts down gracefully when the main application exits.
- [ ] T020 [P] Add docstrings and type hints to all new and modified files.
- [ ] T021 Run `quickstart.md` validation to ensure it's accurate.

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)** -> **Foundational (Phase 2)** -> **User Story 1 (Phase 3)** -> **Polish (Phase 4)**

### Within User Story 1

- T010, T011, T012 (Tests) can be written in parallel.
- T013 depends on T011.
- T014 depends on T012.
- T015 is independent of platform code.
- T016 (main.py) depends on T013, T014, T015.
- T017 (final integration test pass) depends on T016.

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational
3. Complete Phase 3: User Story 1, following the TDD sequence.
4. **STOP and VALIDATE**: Test the MVP by running the application as described in the `quickstart.md`.
5. Complete Phase 4: Polish.

This approach delivers the entire feature as a single, testable MVP.

# Data Model: Todo Application

This document outlines the data structures used in the event-driven todo application.

## Entities

### Todo

Represents a single task item.

**Fields**:

-   `id` (Integer): A unique, auto-incrementing identifier for the todo item.
-   `title` (String): The description of the task. This field is mandatory and cannot be empty.
-   `completed` (Boolean): The status of the task. Defaults to `false`.

**State Transitions**:

-   A `Todo` is created with `completed` as `false`.
-   The `completed` status can be changed to `true` by a `TodoCompleted` event.
-   A `Todo` can be removed from the system by a `TodoDeleted` event.

# Data Model: Todo Application

**Generated**: 2026-01-10

This document outlines the data model for the Todo CLI application, based on the feature specification.

## In-Memory Storage Structure

The application will use two primary Python objects to manage state in memory:

1.  **Todo Storage (Dictionary)**: A dictionary to store the todo items.
    -   **Key**: `integer` (The unique ID of the todo)
    -   **Value**: `dictionary` (The Todo object itself)
2.  **ID Counter (Integer)**: An integer variable that is incremented each time a new todo is created to ensure unique IDs.

## Entity: Todo

Represents a single task. This will be implemented as a Python dictionary with a defined structure.

| Attribute   | Type      | Description                                     | Constraints / Rules         |
|-------------|-----------|-------------------------------------------------|-----------------------------|
| `id`        | `integer` | A unique identifier for the todo.               | Required, Auto-incremented  |
| `title`     | `string`  | The description of the task.                    | Required, Non-empty         |
| `completed` | `boolean` | Indicates whether the task is complete or not.  | Required, Defaults to `false` |

### Example Python Object

```python
{
  "id": 1,
  "title": "Buy milk",
  "completed": False
}
```

### State Transitions

-   **Creation**: A new Todo object is created with a unique `id`, a given `title`, and `completed` set to `False`.
-   **Completion**: The `completed` attribute of an existing Todo can be changed from `False` to `True`. This is a one-way transition.
-   **Deletion**: An existing Todo object can be removed from the Todo Storage.

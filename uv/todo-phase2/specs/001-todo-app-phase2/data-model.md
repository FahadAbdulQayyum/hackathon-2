# Data Model for Phase 2 Todo Application

This document defines the data model for the Todo application, based on the "Key Entities" section of the feature specification.

## Todo Entity

Represents a single task.

### Attributes

| Attribute  | Type    | Description                                      | Constraints              |
|------------|---------|--------------------------------------------------|--------------------------|
| `id`       | integer | A unique identifier for the todo item.           | Auto-incrementing, Read-only |
| `title`    | string  | The description of the task.                     | Required, Non-empty      |
| `completed`| boolean | The status of the task.                          | Defaults to `false`      |

### State Transitions

- A `Todo` item is created with `completed` as `false`.
- The `completed` attribute can be changed from `false` to `true`.
- Once `completed` is `true`, it cannot be changed back to `false`.

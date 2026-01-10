# Todo Service Contract

This document defines the interface for the `TodoService`. The service contains all business logic and is the central point of interaction for the client.

## Interface

### `create_todo(title: str) -> Todo`

Creates a new todo item.

-   **Parameters**:
    -   `title`: The title of the todo. Must be a non-empty string.
-   **Returns**: The newly created `Todo` object.
-   **Raises**: `ValueError` if the title is empty.

### `list_todos() -> List[Todo]`

Returns a list of all todo items.

-   **Parameters**: None.
-   **Returns**: A list of `Todo` objects.

### `complete_todo(id: int) -> Todo`

Marks a todo item as complete.

-   **Parameters**:
    -   `id`: The ID of the todo to complete.
-   **Returns**: The updated `Todo` object.
-   **Raises**: `ValueError` if no todo with the given ID is found.

### `delete_todo(id: int) -> None`

Deletes a todo item.

-   **Parameters**:
    -   `id`: The ID of the todo to delete.
-   **Returns**: None.
-   **Raises**: `ValueError` if no todo with the given ID is found.

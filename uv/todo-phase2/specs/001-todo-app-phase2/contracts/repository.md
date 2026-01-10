# Todo Repository Contract

This document defines the interface for the `TodoRepository`. The repository is responsible for the storage of todo items and provides simple CRUD operations. It contains no business logic.

## Interface

### `create(todo: Todo) -> Todo`

Saves a new todo item to the storage.

-   **Parameters**:
    -   `todo`: The `Todo` object to save.
-   **Returns**: The saved `Todo` object, possibly with the `id` field populated.

### `get_all() -> List[Todo]`

Returns all todo items from the storage.

-   **Parameters**: None.
-   **Returns**: A list of `Todo` objects.

### `get_by_id(id: int) -> Optional[Todo]`

Returns a single todo item by its ID.

-   **Parameters**:
    -   `id`: The ID of the todo to retrieve.
-   **Returns**: The `Todo` object if found, otherwise `None`.

### `update(todo: Todo) -> Todo`

Updates an existing todo item in the storage.

-   **Parameters**:
    -   `todo`: The `Todo` object to update.
-   **Returns**: The updated `Todo` object.

### `delete(id: int) -> None`

Deletes a todo item from the storage.

-   **Parameters**:
    -   `id`: The ID of the todo to delete.
-   **Returns**: None.

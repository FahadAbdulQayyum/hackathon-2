# Service Contract: TodoService

This document defines the public interface for the `TodoService`.

## Methods

### `create_todo(title: str) -> Todo`
Creates a new todo item.
- **Parameters**:
  - `title`: The title of the todo. Must be a non-empty string.
- **Returns**: The created `Todo` object.
- **Errors**: Raises `ValueError` if the title is empty.

### `list_todos() -> list[Todo]`
Retrieves all todo items.
- **Returns**: A list of all `Todo` objects.

### `complete_todo(id: int) -> Todo`
Marks a todo item as complete.
- **Parameters**:
  - `id`: The ID of the todo to complete.
- **Returns**: The updated `Todo` object.
- **Errors**: Raises `ValueError` if no todo with the given ID is found.

### `delete_todo(id: int) -> None`
Deletes a todo item.
- **Parameters**:
  - `id`: The ID of the todo to delete.
- **Errors**: Raises `ValueError` if no todo with the given ID is found.
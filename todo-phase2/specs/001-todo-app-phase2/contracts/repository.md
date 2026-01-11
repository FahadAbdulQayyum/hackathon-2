# Repository Contract: TodoRepository

This document defines the public interface for the `TodoRepository`. This repository is responsible for data access and contains no business logic.

## Methods

### `create(todo: Todo) -> Todo`
Creates and stores a new todo item.
- **Parameters**:
  - `todo`: The `Todo` object to save.
- **Returns**: The created `Todo` object with the new `id`.

### `get_all() -> List[Todo]`
Retrieves all todo items.
- **Returns**: A list of all `Todo` objects.

### `get_by_id(id: int) -> Optional[Todo]`
Retrieves a single todo item by its ID.
- **Parameters**:
  - `id`: The ID of the todo.
- **Returns**: The `Todo` object if found, otherwise `None`.

### `update(todo: Todo) -> Todo`
Updates an existing todo item.
- **Parameters**:
  - `todo`: The `Todo` object to update.
- **Returns**: The updated `Todo` object.
- **Errors**: Raises `ValueError` if the todo is not found.

### `delete(id: int) -> None`
Deletes a todo item by its ID.
- **Parameters**:
  - `id`: The ID of the todo to delete.
- **Errors**: Raises `ValueError` if the todo is not found.

### `_load_todos_from_file(file_path: str) -> Dict[int, Todo]`
Loads todo items from a JSON file.
- **Parameters**:
  - `file_path`: The path to the JSON file.
- **Returns**: A dictionary of Todo objects, keyed by ID.

### `_save_todos_to_file(todos: Dict[int, Todo], file_path: str) -> None`
Saves todo items to a JSON file.
- **Parameters**:
  - `todos`: A dictionary of Todo objects to save.
  - `file_path`: The path to the JSON file.
- **Returns**: None.
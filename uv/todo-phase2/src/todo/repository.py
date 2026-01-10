# src/todo/repository.py
from typing import Dict, List, Optional
from src.todo.models import Todo

class TodoRepository:
    """
    Manages the in-memory storage of todo items and provides simple CRUD operations.
    Contains no business logic.
    """
    def __init__(self):
        self._todos: Dict[int, Todo] = {}
        self._next_id = 1

    def create(self, todo: Todo) -> Todo:
        """
        Saves a new todo item to the storage.
        """
        if todo.id is None:
            todo.id = self._next_id
            self._next_id += 1
        self._todos[todo.id] = todo
        return todo

    def get_by_id(self, id: int) -> Optional[Todo]:
        """
        Returns a single todo item by its ID.
        """
        return self._todos.get(id)

    def get_all(self) -> List[Todo]:
        """
        Returns all todo items from the storage.
        """
        return list(self._todos.values())

    def update(self, todo: Todo) -> Todo:
        """
        Updates an existing todo item in the storage.
        """
        if todo.id is None or todo.id not in self._todos:
            raise ValueError(f"Todo with ID {todo.id} not found for update.")
        self._todos[todo.id] = todo
        return todo

    def delete(self, id: int) -> None:
        """
        Deletes a todo item from the storage.
        """
        if id not in self._todos:
            raise ValueError(f"Todo with ID {id} not found for deletion.")
        del self._todos[id]

# src/todo/repository.py
import json
import os
from typing import Dict, List, Optional
from src.todo.models import Todo

TODO_FILE = "todos.json"

class TodoRepository:
    """
    Manages the file-based JSON storage of todo items and provides simple CRUD operations.
    Contains no business logic.
    """
    def __init__(self):
        self._todos: Dict[int, Todo] = {}
        self._next_id = 1
        self._load_todos_from_file()

    def _load_todos_from_file(self) -> None:
        """
        Loads todo items from the JSON file.
        """
        if os.path.exists(TODO_FILE):
            with open(TODO_FILE, 'r') as f:
                data = json.load(f)
                for todo_data in data:
                    todo = Todo(title=todo_data['title'], completed=todo_data['completed'])
                    todo.id = todo_data['id']
                    self._todos[todo.id] = todo
                if self._todos:
                    self._next_id = max(self._todos.keys()) + 1

    def _save_todos_to_file(self) -> None:
        """
        Saves todo items to the JSON file.
        """
        with open(TODO_FILE, 'w') as f:
            # Convert dataclass objects to dicts for JSON serialization
            json_data = [todo.__dict__ for todo in self._todos.values()]
            json.dump(json_data, f, indent=4)

    def create(self, todo: Todo) -> Todo:
        """
        Saves a new todo item to the storage.
        """
        if todo.id is None:
            todo.id = self._next_id
            self._next_id += 1
        self._todos[todo.id] = todo
        self._save_todos_to_file()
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
        self._save_todos_to_file()
        return todo

    def delete(self, id: int) -> None:
        """
        Deletes a todo item from the storage.
        """
        if id not in self._todos:
            raise ValueError(f"Todo with ID {id} not found for deletion.")
        del self._todos[id]
        self._save_todos_to_file()

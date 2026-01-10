# src/todo/service.py
from typing import List
from src.todo.models import Todo
from src.todo.repository import TodoRepository

class TodoService:
    """
    Contains all business rules and manages the todo lifecycle.
    """
    def __init__(self, repository: TodoRepository):
        self._repository = repository

    def create_todo(self, title: str) -> Todo:
        """
        Creates a new todo item.
        """
        if not title or not title.strip():
            raise ValueError("Todo title cannot be empty.")
        
        new_todo = Todo(title=title.strip())
        self._repository.create(new_todo)
        return new_todo

    def list_todos(self) -> List[Todo]:
        """
        Returns a list of all todo items.
        """
        return self._repository.get_all()

    def complete_todo(self, id: int) -> Todo:
        """
        Marks a todo item as complete.
        """
        todo = self._repository.get_by_id(id)
        if todo is None:
            raise ValueError(f"Todo with ID {id} not found.")
        if todo.completed:
            raise ValueError(f"Todo with ID {id} is already completed.")
        
        todo.completed = True
        self._repository.update(todo)
        return todo

    def delete_todo(self, id: int) -> None:
        """
        Deletes a todo item.
        """
        self._repository.delete(id)

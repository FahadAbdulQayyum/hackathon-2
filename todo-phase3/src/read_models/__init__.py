from typing import List
from src.models import Todo
from src.events import TodoCreated, TodoCompleted, TodoDeleted

class ReadModel:
    def __init__(self):
        self.todos: List[Todo] = []

    def handle_event(self, event):
        if isinstance(event, TodoCreated):
            self.todos.append(Todo(id=event.id, title=event.title))
        elif isinstance(event, TodoCompleted):
            for todo in self.todos:
                if todo.id == event.id:
                    todo.completed = True
                    break
        elif isinstance(event, TodoDeleted):
            self.todos = [todo for todo in self.todos if todo.id != event.id]

    def get_todos(self):
        return self.todos

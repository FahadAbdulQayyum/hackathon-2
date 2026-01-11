from dataclasses import dataclass, field
from typing import List
from src.events import TodoCreated, TodoCompleted, TodoDeleted

@dataclass
class Todo:
    id: int
    title: str
    completed: bool = False

@dataclass
class TodoAggregate:
    todos: List[Todo] = field(default_factory=list)

    def apply(self, event):
        if isinstance(event, TodoCreated):
            self.todos.append(Todo(id=event.id, title=event.title))
        elif isinstance(event, TodoCompleted):
            for todo in self.todos:
                if todo.id == event.id:
                    todo.completed = True
                    break
        elif isinstance(event, TodoDeleted):
            self.todos = [todo for todo in self.todos if todo.id != event.id]

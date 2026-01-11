from src.bus import EventBus
from src.commands import CreateTodo, CompleteTodo, DeleteTodo
from src.events import TodoCreated, TodoCompleted, TodoDeleted
from src.models import TodoAggregate

class CommandHandler:
    def __init__(self, event_bus: EventBus, todo_aggregate: TodoAggregate, next_id_holder: dict):
        self.event_bus = event_bus
        self.todo_aggregate = todo_aggregate
        self.next_id_holder = next_id_holder

    def handle(self, command):
        if isinstance(command, CreateTodo):
            self.create_todo(command)
        elif isinstance(command, CompleteTodo):
            self.complete_todo(command)
        elif isinstance(command, DeleteTodo):
            self.delete_todo(command)
        # Add other command handlers here

    def create_todo(self, command: CreateTodo):
        if not command.title:
            raise ValueError("Title cannot be empty")
        
        event = TodoCreated(id=self.next_id_holder["value"], title=command.title)
        self.next_id_holder["value"] += 1
        self.event_bus.publish(event)

    def complete_todo(self, command: CompleteTodo):
        # Check if todo exists and is not already completed
        if not any(todo.id == command.id and not todo.completed for todo in self.todo_aggregate.todos):
            raise ValueError(f"Todo with ID {command.id} not found or already completed.")
        
        event = TodoCompleted(id=command.id)
        self.event_bus.publish(event)

    def delete_todo(self, command: DeleteTodo):
        # Check if todo exists
        if not any(todo.id == command.id for todo in self.todo_aggregate.todos):
            raise ValueError(f"Todo with ID {command.id} not found.")
        
        event = TodoDeleted(id=command.id)
        self.event_bus.publish(event)

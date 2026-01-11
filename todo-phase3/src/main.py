from src.bus import EventBus
from src.commands import CreateTodo, CompleteTodo, DeleteTodo
from src.handlers import CommandHandler
from src.models import TodoAggregate
from src.read_models import ReadModel
from src.events import Event # Import the base Event class
import sys

def main():
    event_bus = EventBus()
    todo_aggregate = TodoAggregate()
    read_model = ReadModel()
    next_id_holder = {"value": 1} # Shared mutable object for next_id

    # Subscribe read model and todo_aggregate to events
    event_bus.subscribe(Event, read_model.handle_event)
    event_bus.subscribe(Event, todo_aggregate.apply)

    command_handler = CommandHandler(event_bus, todo_aggregate, next_id_holder)

    print("Todo CLI Application")
    print("Commands: create <title>, complete <id>, delete <id>, list, exit")

    while True:
        try:
            command_line = input("> ").strip().split(maxsplit=1)
            action = command_line[0].lower()
            args = command_line[1] if len(command_line) > 1 else ""

            if action == "create":
                if not args:
                    print("Error: create command requires a title.")
                    continue
                command_handler.handle(CreateTodo(title=args))
                print(f"Created todo: '{args}' (ID: {next_id_holder['value'] - 1})") # ID will have been incremented
            elif action == "complete":
                try:
                    todo_id = int(args)
                    command_handler.handle(CompleteTodo(id=todo_id))
                    print(f"Completed todo with ID: {todo_id}")
                except ValueError as e:
                    print(f"Error: {e}")
            elif action == "delete":
                try:
                    todo_id = int(args)
                    command_handler.handle(DeleteTodo(id=todo_id))
                    print(f"Deleted todo with ID: {todo_id}")
                except ValueError as e:
                    print(f"Error: {e}")
            elif action == "list":
                todos = read_model.get_todos()
                if not todos:
                    print("No todos yet.")
                else:
                    for todo in todos:
                        status = "[X]" if todo.completed else "[ ]"
                        print(f"{status} {todo.id}: {todo.title}")
            elif action == "exit":
                print("Exiting application.")
                sys.exit(0)
            else:
                print("Unknown command.")
        except Exception as e:
            print(f"An unexpected error occurred: {e}")

if __name__ == "__main__":
    main()

# src/todo/cli.py
import argparse
from typing import List
from src.todo.models import Todo
from src.todo.service import TodoService
from src.todo.repository import TodoRepository

class TodoCLI:
    """
    Command-line interface for the Todo application.
    Accepts user commands, sends requests to Todo Service, and displays responses.
    Contains no business logic.
    """
    def __init__(self, service: TodoService):
        self._service = service
        self.parser = self._setup_parser()

    def _setup_parser(self):
        parser = argparse.ArgumentParser(description="A simple Todo CLI application.")
        subparsers = parser.add_subparsers(dest="command", help="Available commands")

        # Create command
        create_parser = subparsers.add_parser("create", help="Create a new todo item")
        create_parser.add_argument("title", type=str, help="The title of the todo item")
        
        # List command
        list_parser = subparsers.add_parser("list", help="List all todo items")
        
        # Complete command
        complete_parser = subparsers.add_parser("complete", help="Mark a todo item as complete")
        complete_parser.add_argument("id", type=int, help="The ID of the todo item to complete")
        
        # Delete command
        delete_parser = subparsers.add_parser("delete", help="Delete a todo item")
        delete_parser.add_argument("id", type=int, help="The ID of the todo item to delete")
        
        return parser

    def run(self, args: List[str]):
        """
        Runs the CLI application with the given arguments.
        """
        parsed_args = self.parser.parse_args(args)

        if parsed_args.command == "create":
            try:
                todo = self._service.create_todo(parsed_args.title)
                print(f"Todo created: ID={todo.id}, Title='{todo.title}'")
            except ValueError as e:
                print(f"Error: {e}")
        elif parsed_args.command == "list":
            todos = self._service.list_todos()
            if not todos:
                print("No todo items found.")
            else:
                for todo in todos:
                    status = "✅" if todo.completed else "❌"
                    print(f"[{status}] ID={todo.id}, Title='{todo.title}'")
        elif parsed_args.command == "complete":
            try:
                todo = self._service.complete_todo(parsed_args.id)
                print(f"Todo completed: ID={todo.id}, Title='{todo.title}'")
            except ValueError as e:
                print(f"Error: {e}")
        elif parsed_args.command == "delete":
            try:
                self._service.delete_todo(parsed_args.id)
                print(f"Todo with ID={parsed_args.id} deleted.")
            except ValueError as e:
                print(f"Error: {e}")
        else:
            self.parser.print_help()

# main.py
import sys
from src.todo.repository import TodoRepository
from src.todo.service import TodoService
from src.todo.cli import TodoCLI

if __name__ == "__main__":
    repository = TodoRepository()
    service = TodoService(repository)
    cli = TodoCLI(service)
    cli.run(sys.argv[1:])

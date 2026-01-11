from abc import ABC
from dataclasses import dataclass

class Command(ABC):
    pass

@dataclass
class CreateTodo(Command):
    title: str

@dataclass
class CompleteTodo(Command):
    id: int

@dataclass
class DeleteTodo(Command):
    id: int

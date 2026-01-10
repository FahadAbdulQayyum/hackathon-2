# src/todo/models.py
from dataclasses import dataclass, field

@dataclass
class Todo:
    """
    Represents a single todo item.
    """
    id: int = field(init=False)
    title: str
    completed: bool = False

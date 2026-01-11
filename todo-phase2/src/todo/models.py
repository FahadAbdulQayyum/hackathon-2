# src/todo/models.py
from dataclasses import dataclass, field
from typing import Optional

@dataclass
class Todo:
    """
    Represents a single todo item.
    """
    id: Optional[int] = field(default=None, init=False)
    title: str
    completed: bool = False

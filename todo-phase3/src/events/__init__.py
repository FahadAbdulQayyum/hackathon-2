from abc import ABC
from dataclasses import dataclass

class Event(ABC):
    pass

@dataclass
class TodoCreated(Event):
    id: int
    title: str

@dataclass
class TodoCompleted(Event):
    id: int

@dataclass
class TodoDeleted(Event):
    id: int

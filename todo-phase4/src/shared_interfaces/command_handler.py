from abc import ABC, abstractmethod

class ICommandHandler(ABC):
    """
    Interface for a handler that can execute commands.
    """
    @abstractmethod
    def execute(self, command_name: str) -> None:
        """
        Executes a command based on its name.
        """
        pass

from abc import ABC, abstractmethod

class IScheduler(ABC):
    """
    Interface for a service that can schedule and run commands.
    """

    @abstractmethod
    def schedule(self, command_name: str, interval_seconds: int) -> None:
        """
        Registers a command to be executed at a specified interval.
        
        Args:
            command_name: The name of the command to execute.
            interval_seconds: The frequency in seconds.
        """
        pass

    @abstractmethod
    def start(self) -> None:
        """
        Starts the scheduler. Depending on the implementation,
        this may be a blocking call.
        """
        pass

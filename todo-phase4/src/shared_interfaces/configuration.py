from abc import ABC, abstractmethod
from typing import Any

class IConfigurationProvider(ABC):
    """
    Interface for a service that provides non-secret configuration values.
    """

    @abstractmethod
    def get(self, key: str, default: Any = None) -> Any:
        """
        Retrieves a configuration value for a given key.
        
        Args:
            key: The configuration key to retrieve.
            default: The value to return if the key is not found.
            
        Returns:
            The configuration value.
        """
        pass

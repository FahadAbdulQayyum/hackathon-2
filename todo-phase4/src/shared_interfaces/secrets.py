from abc import ABC, abstractmethod

class ISecretsProvider(ABC):
    """
    Interface for a service that provides secret values.
    """

    @abstractmethod
    def get(self, key: str) -> str:
        """
        Retrieves a secret value for a given key.
        
        Args:
            key: The secret key to retrieve.
            
        Returns:
            The secret value.
        """
        pass

import logging
from src.shared_interfaces.secrets import ISecretsProvider

logger = logging.getLogger(__name__)

class SecretsProvider(ISecretsProvider):
    """
    A dummy secrets provider for demonstration purposes.
    """
    def get(self, key: str) -> str:
        """
        Retrieves a secret value for a given key.
        For demonstration, returns a placeholder string.
        """
        logger.info(f"Retrieving dummy secret for key: {key}")
        return f"dummy_secret_for_{key}"

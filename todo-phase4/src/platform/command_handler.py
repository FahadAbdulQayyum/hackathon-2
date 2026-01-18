import logging
from src.shared_interfaces.command_handler import ICommandHandler
from src.shared_interfaces.configuration import IConfigurationProvider

logger = logging.getLogger(__name__)

class ApplicationCommandHandler(ICommandHandler):
    """
    Handles application-specific commands.
    """
    def __init__(self, config_provider: IConfigurationProvider):
        self._config = config_provider
        logger.info("ApplicationCommandHandler initialized.")

    def execute(self, command_name: str) -> None:
        logger.info(f"Attempting to execute command: {command_name}")
        if command_name == "cleanup_completed_todos":
            cleanup_interval = self._config.get("general.cleanup_interval", "30")
            logger.info(f"Executing cleanup_completed_todos command. Configured interval: {cleanup_interval} seconds.")
            # In a real application, the actual cleanup logic would go here.
            # For now, it just logs.
        else:
            logger.warning(f"Unknown command received: {command_name}")

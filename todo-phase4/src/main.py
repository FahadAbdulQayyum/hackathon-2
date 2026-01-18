import logging
import os
import time
from src.platform.configuration import ConfigurationProvider
from src.platform.secrets import SecretsProvider
from src.platform.scheduler import Scheduler
from src.platform.command_handler import ApplicationCommandHandler

# Configure basic logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

DEFAULT_CONFIG_FILE_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'config.ini')
CONFIG_FILE_PATH = os.environ.get("TODO_CONFIG_PATH", DEFAULT_CONFIG_FILE_PATH)

def main() -> None:
    """
    Main entry point for the application.
    Initializes and starts the platform services.
    """
    logger.info("Starting application...")

    # 1. Instantiate the ConfigurationProvider
    config_provider = ConfigurationProvider(CONFIG_FILE_PATH)

    # 2. Instantiate the SecretsProvider
    secrets_provider = SecretsProvider()

    # 3. Instantiate the core application's command handler
    # (Assuming ApplicationCommandHandler is the core handler for now)
    command_handler = ApplicationCommandHandler(config_provider)

    # 4. Instantiate the Scheduler
    scheduler = Scheduler(command_handler)

    # 5. Get cleanup interval from ConfigurationProvider
    cleanup_interval_str = config_provider.get("general.cleanup_interval", "30")
    try:
        cleanup_interval = int(cleanup_interval_str)
    except ValueError:
        logger.warning(f"Invalid cleanup_interval '{cleanup_interval_str}' in config.ini. Using default 30 seconds.")
        cleanup_interval = 30

    # 6. Schedule the cleanup_completed_todos command
    logger.info(f"Scheduling 'cleanup_completed_todos' every {cleanup_interval} seconds.")
    scheduler.schedule("cleanup_completed_todos", cleanup_interval)

    # 7. Start the scheduler
    scheduler.start()

    try:
        logger.info("Application is running. Press Ctrl+C to exit.")
        while True:
            time.sleep(1) # Keep main thread alive
    except KeyboardInterrupt:
        logger.info("Ctrl+C pressed. Stopping application...")
    finally:
        # 8. Add graceful shutdown for the scheduler
        logger.info("Stopping scheduler...")
        scheduler.stop()
        logger.info("Application stopped.")

if __name__ == "__main__":
    main()

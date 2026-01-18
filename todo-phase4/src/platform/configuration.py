import configparser
import logging
from src.shared_interfaces.configuration import IConfigurationProvider
from typing import Any

logger = logging.getLogger(__name__)

class ConfigurationProvider(IConfigurationProvider):
    """
    A configuration provider that reads settings from a .ini file.
    """
    def __init__(self, config_path: str):
        self._config = configparser.ConfigParser()
        logger.info(f"Attempting to load configuration from: {config_path}")
        if not self._config.read(config_path):
            logger.error(f"Configuration file not found at: {config_path}")
            raise FileNotFoundError(f"Configuration file not found at: {config_path}")
        logger.info(f"Configuration loaded successfully from: {config_path}")

    def get(self, key: str, default: Any = None) -> Any:
        """
        Retrieves a value from the configuration.
        The key should be in the format "section.key".
        """
        logger.debug(f"Attempting to get configuration key: {key}")
        if '.' not in key:
            logger.warning(f"Key '{key}' is not in 'section.key' format. Returning default value.")
            return default
        try:
            section, option = key.split('.')
            value = self._config.get(section, option)
            logger.debug(f"Retrieved value for key '{key}': {value}")
            return value
        except (configparser.NoSectionError, configparser.NoOptionError):
            logger.info(f"Key '{key}' not found in configuration. Returning default value.")
            return default

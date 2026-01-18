import pytest
import os
import configparser
from typing import Any

from src.shared_interfaces.configuration import IConfigurationProvider
from src.platform.configuration import ConfigurationProvider # Import the real provider

def test_configuration_provider_reads_from_ini(tmp_path: Path) -> None:
    """
    Tests that the ConfigurationProvider correctly reads values from a .ini file.
    """
    # Setup: Create a dummy config.ini file
    config_content = """
    [general]
    cleanup_interval = 30
    log_level = INFO
    [database]
    host = localhost
    port = 5432
    """
    config_file = tmp_path / "config.ini"
    config_file.write_text(config_content)

    # Instantiate the real ConfigurationProvider, passing the path to the config file
    # This test should now fail because ConfigurationProvider is not yet implemented (T013)
    # or because it doesn't correctly read the values.
    provider = ConfigurationProvider(config_file) # Assuming constructor takes path

    # Assertions - these should fail initially
    assert provider.get("general.cleanup_interval") == "30"
    assert provider.get("general.log_level") == "INFO"
    assert provider.get("database.host") == "localhost"
    assert provider.get("database.port") == "5432"
    assert provider.get("nonexistent_key", "default_value") == "default_value"

# Contract: Configuration Provider

This document describes the interface for the Configuration Provider service.

## Interface: `IConfigurationProvider`

The `IConfigurationProvider` provides access to non-secret configuration values for the application.

### Methods

- `get(key: str, default: any = None) -> any`: Retrieves a configuration value for a given key.

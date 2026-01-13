# Contract: Secrets Provider

This document describes the interface for the Secrets Provider service.

## Interface: `ISecretsProvider`

The `ISecretsProvider` provides access to secret values for the application. Implementations must ensure that secrets are not logged or exposed.

### Methods

- `get(key: str) -> str`: Retrieves a secret value for a given key.

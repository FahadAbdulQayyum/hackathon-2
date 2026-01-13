# Contract: Scheduler

This document describes the interface for the Scheduler service.

## Interface: `IScheduler`

The `IScheduler` provides a mechanism for registering and running commands at a recurring interval.

### Methods

- `schedule(command_name: str, interval_seconds: int)`: Registers a command to be executed at the specified interval.
- `start()`: Starts the scheduler loop. This is expected to be a blocking call or to run in a background thread.

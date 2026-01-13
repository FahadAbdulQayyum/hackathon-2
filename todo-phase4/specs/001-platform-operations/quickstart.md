# Quickstart Guide

This guide explains how to run the application with the new platform architecture.

## Execution

The application is run via the main entry point `src/main.py`. This script is responsible for initializing and wiring together all the application and platform components.

### Command

To run the application, execute the following command from the root of the project:

```bash
python -m src.main
```

### Behavior

On startup, the application will:
1.  Initialize the platform services (Configuration Provider, Secrets Provider, Scheduler).
2.  Inject these services into the core application.
3.  Register the `cleanup_completed_todos` command with the scheduler based on the interval defined in the external configuration.
4.  Start the core application's event loop and the scheduler.
5.  The application will now be running, and the cleanup task will execute automatically at the configured interval.

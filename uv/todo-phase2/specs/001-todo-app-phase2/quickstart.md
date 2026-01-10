# Quickstart for Phase 2 Todo Application

This document provides a brief guide on how to get the application running.

## Prerequisites

- Python 3.11 or higher.

## Installation

1.  Clone the repository.
2.  There are no external dependencies to install.

## Running the application

The application is run from the command line. The main entry point is `src/main.py`.

### Create a todo

```bash
python src/main.py create "My first todo"
```

### List all todos

```bash
python src/main.py list
```

### Complete a todo

```bash
python src/main.py complete 1
```

### Delete a todo

```bash
python src/main.py delete 1
```

# Quickstart: Todo CLI Application

**Generated**: 2026-01-10

This guide provides instructions on how to run and use the Todo CLI application.

## Prerequisites

-   Python 3.x installed and available in your system's PATH.

## Running the Application

1.  Navigate to the `src` directory containing the application script.
2.  Run the application using the Python interpreter:

    ```bash
    python todo_cli.py
    ```

## How to Use

The application accepts commands directly from the command line.

### Add a new todo

```bash
python todo_cli.py add "Your new todo title here"
```

### List all todos

```bash
python todo_cli.py list
```

### Mark a todo as complete

```bash
# Replace '1' with the ID of the todo you want to complete
python todo_cli.py complete 1
```

### Delete a todo

```bash
# Replace '1' with the ID of the todo you want to delete
python todo_cli.py delete 1
```

### Exit the application

The script runs, performs the command, and exits. For an interactive loop (if implemented), you would use a command like `exit`.

# Quickstart Guide: Todo Application

This guide provides a quick overview of how to use the CLI for the Todo application.

## Prerequisites
- Python 3.11 installed
- You are in the root directory of the project.

## Running the Application
To start the application, run:
```bash
python -m src.main
```

## Commands

### Create a new todo
To create a new todo item, use the `create` command followed by the title.
```bash
create My first todo item
```
**Success Output**:
```
Success: Todo 'My first todo item' created.
```
**Error Output (empty title)**:
```
Error: Title cannot be empty.
```

### List all todos
To see all your todo items, use the `list` command.
```bash
list
```
**Output (with items)**:
```
ID | Title              | Status
------------------------------------
1  | My first todo item | Incomplete
2  | Another todo       | Complete
```
**Output (no items)**:
```
No todo items found.
```

### Complete a todo
To mark a todo item as complete, use the `complete` command followed by the ID of the todo.
```bash
complete 1
```
**Success Output**:
```
Success: Todo 1 marked as complete.
```
**Error Output (invalid ID)**:
```
Error: Todo with ID 1 not found.
```

### Delete a todo
To delete a todo item, use the `delete` command followed by the ID of the todo.
```bash
delete 1
```
**Success Output**:
```
Success: Todo 1 deleted.
```
**Error Output (invalid ID)**:
```
Error: Todo with ID 1 not found.
```
"""A simple command-line interface (CLI) todo application."""

import sys

# In-memory data stores
todos = {}
next_id = 1

def handle_add(title):

    """Adds a new todo item to the in-memory store.



    Args:

        title (str): The title of the todo item.



    Returns:

        str: A message indicating success or an error.

    """

    global next_id

    if not title or not title.strip():

        return "Error: Todo title cannot be empty."

    todos[next_id] = {"id": next_id, "title": title, "completed": False}

    msg = f"Added todo: '{title}' with ID: {next_id}"

    next_id += 1

    return msg



def handle_list():



    """Lists all todo items from the in-memory store.







    Returns:



        str: A multi-line string of all todos or a message if no todos exist.



    """

    if not todos:

        return "No todos yet."

    output = []

    for todo_id, todo in todos.items():

        status = "Completed" if todo["completed"] else "Not Completed"

        output.append(f"ID: {todo_id}, Title: {todo['title']}, Status: {status}")

    return "\n".join(output)



def handle_complete(todo_id_str):



    """Marks a todo item as complete in the in-memory store.







    Args:



        todo_id_str (str): The string representation of the todo ID.







    Returns:



        str: A message indicating success or an error.



    """



    try:



        todo_id = int(todo_id_str)



        if todo_id in todos:



            todos[todo_id]["completed"] = True



            return f"Todo {todo_id} marked as complete."



        else:



            return f"Error: Todo with ID {todo_id} not found."



    except ValueError:



        return f"Error: Invalid ID format '{todo_id_str}'."







def handle_delete(todo_id_str):







    """Deletes a todo item from the in-memory store.















    Args:







        todo_id_str (str): The string representation of the todo ID.















    Returns:







        str: A message indicating success or an error.







    """







    try:







        todo_id = int(todo_id_str)







        if todo_id in todos:







            del todos[todo_id]







            return f"Todo {todo_id} deleted."







        else:







            return f"Error: Todo with ID {todo_id} not found."







    except ValueError:







        return f"Error: Invalid ID format '{todo_id_str}'."











def main():

    """Main function to run the CLI application."""

    if len(sys.argv) < 2:

        print("Usage: python todo_cli.py <command> [args]")

        return



    command = sys.argv[1]



    if command == "add":

        if len(sys.argv) > 2:

            title = " ".join(sys.argv[2:])

            result = handle_add(title)

            print(result)

        else:

            print("Error: Missing title for add command.")

    elif command == "list":

        result = handle_list()

        print(result)

    elif command == "complete":

        if len(sys.argv) > 2:

            handle_complete(sys.argv[2])

        else:

            print("Error: Missing id for complete command.")

    elif command == "delete":

        if len(sys.argv) > 2:

            handle_delete(sys.argv[2])

        else:

            print("Error: Missing id for delete command.")

    else:

        print(f"Unknown command: {command}")



if __name__ == "__main__":
    main()
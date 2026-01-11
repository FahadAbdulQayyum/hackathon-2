"""Unit tests for the todo_cli application."""
import unittest
import sys

# Add src to path to allow importing todo_cli
sys.path.append('src')
import todo_cli

class TestTodoCLI(unittest.TestCase):

    def setUp(self):
        """Reset the in-memory store before each test."""
        todo_cli.todos.clear()
        todo_cli.next_id = 1

    def test_initial_state(self):
        """Test that the initial state is empty."""
        self.assertEqual(len(todo_cli.todos), 0)
        self.assertEqual(todo_cli.next_id, 1)

    def test_add_todo(self):
        """Test successfully adding a new todo."""
        result = todo_cli.handle_add("Buy milk")
        self.assertEqual(len(todo_cli.todos), 1)
        self.assertEqual(todo_cli.todos[1]["title"], "Buy milk")
        self.assertFalse(todo_cli.todos[1]["completed"])
        self.assertEqual(result, "Added todo: 'Buy milk' with ID: 1")

    def test_add_empty_title(self):
        """Test that adding a todo with an empty title is rejected."""
        result = todo_cli.handle_add("")
        self.assertEqual(len(todo_cli.todos), 0)
        self.assertEqual(result, "Error: Todo title cannot be empty.")

    def test_list_empty(self):
        """Test listing when there are no todos."""
        result = todo_cli.handle_list()
        self.assertEqual(result, "No todos yet.")

    def test_list_multiple_todos(self):
        """Test listing multiple todos."""
        todo_cli.handle_add("First todo")
        todo_cli.handle_add("Second todo")
        result = todo_cli.handle_list()
        expected_output = (
            "ID: 1, Title: First todo, Status: Not Completed\n"
            "ID: 2, Title: Second todo, Status: Not Completed"
        )
        self.assertEqual(result, expected_output)

    def test_complete_todo(self):
        """Test successfully completing a todo."""
        todo_cli.handle_add("A task")
        result = todo_cli.handle_complete("1")
        self.assertTrue(todo_cli.todos[1]["completed"])
        self.assertEqual(result, "Todo 1 marked as complete.")

    def test_complete_non_existent_todo(self):
        """Test completing a non-existent todo."""
        result = todo_cli.handle_complete("99")
        self.assertEqual(result, "Error: Todo with ID 99 not found.")

    def test_delete_todo(self):
        """Test successfully deleting a todo."""
        todo_cli.handle_add("A task")
        self.assertIn(1, todo_cli.todos)
        result = todo_cli.handle_delete("1")
        self.assertNotIn(1, todo_cli.todos)
        self.assertEqual(result, "Todo 1 deleted.")

    def test_delete_non_existent_todo(self):
        """Test deleting a non-existent todo."""
        result = todo_cli.handle_delete("99")
        self.assertEqual(result, "Error: Todo with ID 99 not found.")

    def test_complete_invalid_id_format(self):
        """Test completing a todo with an invalid ID format."""
        result = todo_cli.handle_complete("abc")
        self.assertEqual(result, "Error: Invalid ID format 'abc'.")

    def test_delete_invalid_id_format(self):
        """Test deleting a todo with an invalid ID format."""
        result = todo_cli.handle_delete("xyz")
        self.assertEqual(result, "Error: Invalid ID format 'xyz'.")







if __name__ == '__main__':
    unittest.main()

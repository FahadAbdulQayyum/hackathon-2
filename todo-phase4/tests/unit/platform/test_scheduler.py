import unittest
import time
from unittest.mock import Mock
from src.platform.scheduler import Scheduler

class TestScheduler(unittest.TestCase):

    def test_scheduler_calls_handler_after_delay(self) -> None:
        """
        Tests that the Scheduler calls the command handler's execute method after the specified delay.
        """
        # Create a mock command handler
        mock_handler = Mock()

        # Instantiate the scheduler with the handler
        scheduler = Scheduler(mock_handler)
        
        # Schedule a command
        scheduler.schedule("test_command", 2)
        
        # Start the scheduler
        scheduler.start()
        
        # Wait for a bit longer than the delay
        time.sleep(2.1)
        
        # Stop the scheduler
        scheduler.stop()
        
        # Assert that the handler was called
        mock_handler.execute.assert_called_once_with("test_command")

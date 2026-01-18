import threading
import time
import logging
from typing import Dict, Any
from src.shared_interfaces.scheduler import IScheduler

logger = logging.getLogger(__name__)

class Scheduler(IScheduler):
    """
    A simple scheduler that runs commands at specified intervals in a separate thread.
    """
    def __init__(self, command_handler: Any):
        self._command_handler = command_handler
        self._tasks: Dict[str, Dict[str, Any]] = {}
        self._thread = None
        self._stop_event = threading.Event()
        logger.info("Scheduler initialized.")

    def schedule(self, command_name: str, interval_seconds: int) -> None:
        """
        Registers a command to be executed at a specified interval.
        """
        self._tasks[command_name] = {"interval": interval_seconds, "last_run": time.time()}
        logger.info(f"Command '{command_name}' scheduled to run every {interval_seconds} seconds.")

    def start(self):
        """
        Starts the scheduler in a new thread.
        """
        if self._thread is None or not self._thread.is_alive():
            self._stop_event.clear()
            self._thread = threading.Thread(target=self._run)
            self._thread.daemon = True
            self._thread.start()
            logger.info("Scheduler started.")
        else:
            logger.warning("Attempted to start scheduler, but it is already running.")

    def stop(self):
        """
        Stops the scheduler.
        """
        if self._thread and self._thread.is_alive():
            logger.info("Stopping scheduler...")
            self._stop_event.set()
            self._thread.join()
            logger.info("Scheduler stopped.")
        else:
            logger.warning("Attempted to stop scheduler, but it is not running.")

    def _run(self):
        """
        The main loop of the scheduler.
        """
        logger.debug("Scheduler _run loop started.")
        while not self._stop_event.is_set():
            now = time.time()
            for command_name, task in self._tasks.items():
                if now - task["last_run"] >= task["interval"]:
                    logger.info(f"Executing scheduled command: '{command_name}'")
                    try:
                        self._command_handler.execute(command_name)
                        task["last_run"] = now
                        logger.debug(f"Command '{command_name}' executed. Next run due in {task['interval']} seconds.")
                    except Exception as e:
                        logger.error(f"Error executing command '{command_name}': {e}", exc_info=True)
            time.sleep(1)
        logger.debug("Scheduler _run loop finished.")

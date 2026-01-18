import unittest
import subprocess
import time
import os
import tempfile
from pathlib import Path

class TestCleanupFeature(unittest.TestCase):

    def test_cleanup_removes_completed_todos(self) -> None:
        """
        Tests the end-to-end cleanup feature by running main.py in a subprocess
        and asserting that the cleanup command is logged in stderr.
        """
        # Create a temporary config.ini file
        with tempfile.TemporaryDirectory() as tmpdir:
            config_path = Path(tmpdir) / "config.ini"
            config_content = """
[general]
cleanup_interval = 2
log_level = INFO
            """
            config_path.write_text(config_content)

            # Get the path to src/main.py
            main_py_path = Path(__file__).parent.parent.parent / "src" / "main.py"
            
            # Set PYTHONPATH and TODO_CONFIG_PATH to include the project root and temporary config
            env = os.environ.copy()
            env["PYTHONPATH"] = str(Path(__file__).parent.parent.parent)
            env["TODO_CONFIG_PATH"] = str(config_path)

            # Run src/main.py in a subprocess, redirecting stdout
            # We run it for a short duration to ensure the scheduler triggers at least once
            process = subprocess.Popen(
                ["python", "-u", str(main_py_path)],
                env=env,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True
            )

            # Allow some time for the scheduler to run at least once
            time.sleep(3) 

            # Terminate the process
            process.terminate()
            stdout, stderr = process.communicate(timeout=5)
            # Assert that the cleanup command was executed
            self.assertIn("Executing cleanup_completed_todos command. Configured interval: 2 seconds.", stderr)
            self.assertNotIn("Unknown command", stderr) # Ensure no unknown commands are executed

import os
import sys
import time
from dataclasses import dataclass, field

@dataclass
class Runtime:
    """Tracks the execution lifecycle of the current process."""
    start_time: float = field(default_factory=time.time)
    python_executable: str = field(default_factory=lambda: sys.executable)
    cwd: str = field(default_factory=lambda: os.getcwd())
    arguments: list = field(default_factory=lambda: sys.argv)

    @property
    def elapsed_time(self) -> float:
        return time.time() - self.start_time


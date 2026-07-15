from dataclasses import dataclass, field
import time

@dataclass
class ExecutionReport:
    """Metrics tracker for code generation events."""
    directories_created: int = 0
    files_created: int = 0
    files_skipped: int = 0
    start_time: float = field(default_factory=time.time)

    @property
    def execution_time(self) -> float:
        return time.time() - self.start_time


from abc import ABC, abstractmethod
from tools.framework.models.execution_report import ExecutionReport

class BaseReport(ABC):
    """Abstract base for reporting engine metrics."""
    @abstractmethod
    def display(self, report: ExecutionReport) -> None:
        pass


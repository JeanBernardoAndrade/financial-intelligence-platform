from abc import ABC, abstractmethod

class BaseGenerator(ABC):
    """Core abstract base class for all feature generators."""
    @abstractmethod
    def execute(self) -> None:
        pass


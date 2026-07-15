from abc import ABC, abstractmethod
from pathlib import Path

class BaseWriter(ABC):
    """Abstract base for file writing operations."""
    @abstractmethod
    def write(self, path: Path, content: str) -> bool:
        pass


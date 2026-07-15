from abc import ABC, abstractmethod
from pathlib import Path

class BaseDirectory(ABC):
    """Abstract base for directory creation."""
    @abstractmethod
    def ensure_exists(self, path: Path) -> bool:
        pass


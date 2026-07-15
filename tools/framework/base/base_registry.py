from abc import ABC, abstractmethod
from pathlib import Path
from typing import Dict, Any

class BaseRegistry(ABC):
    """Abstract base for component registry."""
    @abstractmethod
    def update(self, path: Path, data: Dict[str, Any]) -> None:
        pass


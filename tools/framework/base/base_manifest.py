from abc import ABC, abstractmethod
from pathlib import Path
from typing import Dict, Any

class BaseManifest(ABC):
    """Abstract base for manifest management."""
    @abstractmethod
    def load(self, path: Path) -> Dict[str, Any]:
        pass


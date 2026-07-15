from abc import ABC, abstractmethod
from typing import Any, Dict

class BaseTemplate(ABC):
    """Abstract base for template resolution."""
    @abstractmethod
    def render(self, template_str: str, context: Dict[str, Any]) -> str:
        pass


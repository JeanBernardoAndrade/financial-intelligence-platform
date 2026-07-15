from dataclasses import dataclass, field
from typing import List
from .feature import Feature

@dataclass
class Project:
    """Represents the entire platform project state."""
    name: str
    version: str
    features: List[Feature] = field(default_factory=list)


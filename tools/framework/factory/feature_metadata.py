from dataclasses import dataclass, field
from datetime import datetime
from typing import List

@dataclass
class FeatureMetadata:
    id: str
    name: str
    version: str
    author: str
    release: str
    category: str
    description: str
    dependencies: List[str]
    status: str = "Planned"
    created_at: str = field(default_factory=lambda: datetime.now().isoformat())


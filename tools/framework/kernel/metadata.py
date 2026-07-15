from dataclasses import dataclass, field
from datetime import datetime
from typing import Optional
from tools.framework.kernel.version import Version

@dataclass
class ProjectMetadata:
    """Core metadata for the project."""
    author: str = "Jean Bernardo"
    repository: str = "financial-intelligence-platform"
    version: Version = field(default_factory=lambda: Version(1, 0, 0))
    release: str = "1.0.0"
    license: str = "Proprietary"
    description: str = "Financial Intelligence Platform SDK and Automation Core"
    homepage: Optional[str] = None
    created_at: str = field(default_factory=lambda: datetime.now().isoformat())
    updated_at: str = field(default_factory=lambda: datetime.now().isoformat())


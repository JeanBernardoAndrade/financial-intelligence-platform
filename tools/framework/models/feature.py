from dataclasses import dataclass

@dataclass
class Feature:
    """Represents a platform feature to be scaffolded."""
    dev_id: str
    name: str
    description: str
    status: str = "Planned"


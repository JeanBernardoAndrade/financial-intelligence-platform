from dataclasses import dataclass
from functools import total_ordering

@dataclass(frozen=True)
@total_ordering
class Version:
    """Semantic versioning model."""
    major: int
    minor: int
    patch: int

    def __str__(self) -> str:
        return f"{self.major}.{self.minor}.{self.patch}"

    def __lt__(self, other: 'Version') -> bool:
        if not isinstance(other, Version):
            return NotImplemented
        return (self.major, self.minor, self.patch) < (other.major, other.minor, other.patch)

    @classmethod
    def parse(cls, version_str: str) -> 'Version':
        try:
            parts = [int(p) for p in version_str.split(".")]
            if len(parts) != 3:
                raise ValueError
            return cls(*parts)
        except (ValueError, TypeError):
            raise ValueError(f"Invalid version string: {version_str}")


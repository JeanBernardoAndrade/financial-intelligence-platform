import os
import platform
import sys
from dataclasses import dataclass, field

@dataclass(frozen=True)
class Environment:
    """Captures current host OS, python, and environment details."""
    os_name: str = field(default_factory=os.name)
    platform_system: str = field(default_factory=platform.system)
    platform_release: str = field(default_factory=platform.release)
    architecture: str = field(default_factory=lambda: platform.architecture()[0])
    python_version: str = field(default_factory=platform.python_version)
    is_virtual_env: bool = field(default_factory=lambda: hasattr(sys, 'real_prefix') or (hasattr(sys, 'base_prefix') and sys.base_prefix != sys.prefix))
    current_user: str = field(default_factory=lambda: os.environ.get("USER", os.environ.get("USERNAME", "unknown")))
    hostname: str = field(default_factory=platform.node)


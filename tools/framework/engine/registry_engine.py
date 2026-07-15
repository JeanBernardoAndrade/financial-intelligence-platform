import json
from pathlib import Path
from typing import Dict, Any
from tools.framework.base.base_registry import BaseRegistry

class RegistryEngine(BaseRegistry):
    """Concrete registry logic handling."""
    def update(self, path: Path, data: Dict[str, Any]) -> None:
        """Update the feature registry safely."""
        current_data = {}
        if path.exists():
            with open(path, 'r', encoding='utf-8') as f:
                current_data = json.load(f)

        current_data.update(data)

        with open(path, 'w', encoding='utf-8') as f:
            json.dump(current_data, f, indent=4)


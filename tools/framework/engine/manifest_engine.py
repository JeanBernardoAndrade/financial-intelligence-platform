import json
from pathlib import Path
from typing import Dict, Any
from tools.framework.base.base_manifest import BaseManifest

class ManifestEngine(BaseManifest):
    """Concrete manifest logic handling."""
    def load(self, path: Path) -> Dict[str, Any]:
        """Load and parse a JSON manifest file."""
        if not path.exists():
            return {}
        with open(path, 'r', encoding='utf-8') as f:
            return json.load(f)


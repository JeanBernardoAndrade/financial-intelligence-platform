import json
import os
from pathlib import Path
from typing import Any, Dict, Optional
from tools.framework.kernel.exceptions import ConfigurationError

class Configuration:
    """Handles loading and accessing hierarchical configuration."""
    def __init__(self, paths):
        self.paths = paths
        self._config: Dict[str, Any] = {}
        self.reload()

    def reload(self) -> None:
        """Reload configuration from environment and config files."""
        self._config.clear()
        # Default settings
        self._config["environment"] = os.getenv("FIP_ENV", "development")

        # Load JSON config if exists
        config_file = self.paths.root / "config" / "settings.json"
        if config_file.exists():
            try:
                with open(config_file, "r", encoding="utf-8") as f:
                    data = json.load(f)
                    self._config.update(data)
            except Exception as e:
                raise ConfigurationError(f"Failed to load config: {e}")

    def get(self, key: str, default: Any = None) -> Any:
        return self._config.get(key, default)

    def set(self, key: str, value: Any) -> None:
        self._config[key] = value

    def save(self) -> None:
        config_dir = self.paths.root / "config"
        config_dir.mkdir(parents=True, exist_ok=True)
        with open(config_dir / "settings.json", "w", encoding="utf-8") as f:
            json.dump(self._config, f, indent=4)


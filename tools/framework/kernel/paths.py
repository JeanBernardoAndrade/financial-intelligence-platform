from dataclasses import dataclass
from pathlib import Path
from tools.framework.kernel.exceptions import WorkspaceError

@dataclass(frozen=True)
class Paths:
    """Centralized path resolution for the SDK."""
    root: Path

    @property
    def src(self) -> Path: return self._resolve("src")
    @property
    def tools(self) -> Path: return self._resolve("tools")
    @property
    def framework(self) -> Path: return self._resolve("tools/framework")
    @property
    def templates(self) -> Path: return self._resolve("tools/templates")
    @property
    def docs(self) -> Path: return self._resolve("docs")
    @property
    def tests(self) -> Path: return self._resolve("tests")
    @property
    def scripts(self) -> Path: return self._resolve("scripts")
    @property
    def docker(self) -> Path: return self._resolve("docker")
    @property
    def github(self) -> Path: return self._resolve(".github")
    @property
    def automation(self) -> Path: return self._resolve("automation")

    def _resolve(self, relative_path: str) -> Path:
        path = self.root / relative_path
        return path


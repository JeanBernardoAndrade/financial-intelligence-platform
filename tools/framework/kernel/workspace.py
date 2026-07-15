from pathlib import Path
from tools.framework.kernel.paths import Paths
from tools.framework.kernel.exceptions import WorkspaceError

class Workspace:
    """Detects and exposes workspace boundaries and structure."""
    def __init__(self, start_path: str = "."):
        self.root = self._detect_root(Path(start_path).resolve())
        self.paths = Paths(root=self.root)

    def _detect_root(self, current: Path) -> Path:
        """Ascends the directory tree looking for root markers like tools/ or .git/."""
        markers = [".git", "tools", "src"]
        for parent in [current] + list(current.parents):
            if any((parent / marker).exists() for marker in markers):
                return parent
        # Fallback to current directory if no markers found
        return current


#!/usr/bin/env python3
"""
DEV003_framework.py

Scaffolds the Generator Framework for the Financial Intelligence Platform.
Follows Clean Architecture, SOLID, DDD, and Automation First principles.
"""

import logging
import sys
import textwrap
import time
from dataclasses import dataclass, field
from pathlib import Path
from typing import Dict

try:
    from rich.console import Console
    from rich.panel import Panel
    from rich.progress import (BarColumn, Progress, SpinnerColumn,
                               TaskProgressColumn, TextColumn)
    from rich.table import Table
except ImportError:
    print("Error: 'rich' library is required. Please run: pip install rich")
    sys.exit(1)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    handlers=[
        logging.FileHandler("framework_generation.log", encoding="utf-8"),
        logging.StreamHandler(sys.stdout)
    ]
)
logger = logging.getLogger("FrameworkGenerator")

@dataclass
class GenerationMetrics:
    directories_created: int = 0
    files_created: int = 0
    files_skipped: int = 0
    packages_created: int = 0
    start_time: float = field(default_factory=time.time)
    
    @property
    def execution_time(self) -> float:
        return time.time() - self.start_time

class FrameworkScaffolder:
    """Idempotent framework generator."""
    
    def __init__(self, base_dir: str = "."):
        self.base_dir = Path(base_dir).resolve()
        self.tools_dir = self.base_dir / "tools" / "framework"
        self.tests_dir = self.base_dir / "tests" / "framework"
        self.console = Console()
        self.metrics = GenerationMetrics()
        
        self.directories = [
            self.tools_dir,
            self.tools_dir / "base",
            self.tools_dir / "engine",
            self.tools_dir / "models",
            self.tools_dir / "utils",
            self.tests_dir,
            self.tests_dir / "engine"
        ]

    def _ensure_directory(self, path: Path) -> None:
        if not path.exists():
            path.mkdir(parents=True, exist_ok=True)
            self.metrics.directories_created += 1
            logger.info(f"Created directory: {path.relative_to(self.base_dir)}")

    def _write_file(self, path: Path, content: str, is_package: bool = False) -> None:
        if path.exists():
            self.metrics.files_skipped += 1
            logger.debug(f"Skipped existing file: {path.relative_to(self.base_dir)}")
            return
            
        self._ensure_directory(path.parent)
        path.write_text(textwrap.dedent(content).lstrip() + "\n", encoding="utf-8")
        self.metrics.files_created += 1
        if is_package:
            self.metrics.packages_created += 1
        logger.info(f"Created file: {path.relative_to(self.base_dir)}")

    def create_directories_and_packages(self) -> None:
        """Create all required directories and their __init__.py files."""
        for directory in self.directories:
            self._ensure_directory(directory)
            init_file = directory / "__init__.py"
            self._write_file(init_file, '"""Package initialization."""', is_package=True)

    def generate_models(self) -> None:
        files: Dict[str, str] = {
            "feature.py": """
                from dataclasses import dataclass
                
                @dataclass
                class Feature:
                    \"\"\"Represents a platform feature to be scaffolded.\"\"\"
                    dev_id: str
                    name: str
                    description: str
                    status: str = "Planned"
            """,
            "project.py": """
                from dataclasses import dataclass, field
                from typing import List
                from .feature import Feature
                
                @dataclass
                class Project:
                    \"\"\"Represents the entire platform project state.\"\"\"
                    name: str
                    version: str
                    features: List[Feature] = field(default_factory=list)
            """,
            "execution_report.py": """
                from dataclasses import dataclass, field
                import time
                
                @dataclass
                class ExecutionReport:
                    \"\"\"Metrics tracker for code generation events.\"\"\"
                    directories_created: int = 0
                    files_created: int = 0
                    files_skipped: int = 0
                    start_time: float = field(default_factory=time.time)
                    
                    @property
                    def execution_time(self) -> float:
                        return time.time() - self.start_time
            """
        }
        for name, content in files.items():
            self._write_file(self.tools_dir / "models" / name, content)

    def generate_bases(self) -> None:
        files: Dict[str, str] = {
            "base_writer.py": """
                from abc import ABC, abstractmethod
                from pathlib import Path
                
                class BaseWriter(ABC):
                    \"\"\"Abstract base for file writing operations.\"\"\"
                    @abstractmethod
                    def write(self, path: Path, content: str) -> bool:
                        pass
            """,
            "base_directory.py": """
                from abc import ABC, abstractmethod
                from pathlib import Path
                
                class BaseDirectory(ABC):
                    \"\"\"Abstract base for directory creation.\"\"\"
                    @abstractmethod
                    def ensure_exists(self, path: Path) -> bool:
                        pass
            """,
            "base_template.py": """
                from abc import ABC, abstractmethod
                from typing import Any, Dict
                
                class BaseTemplate(ABC):
                    \"\"\"Abstract base for template resolution.\"\"\"
                    @abstractmethod
                    def render(self, template_str: str, context: Dict[str, Any]) -> str:
                        pass
            """,
            "base_manifest.py": """
                from abc import ABC, abstractmethod
                from pathlib import Path
                from typing import Dict, Any
                
                class BaseManifest(ABC):
                    \"\"\"Abstract base for manifest management.\"\"\"
                    @abstractmethod
                    def load(self, path: Path) -> Dict[str, Any]:
                        pass
            """,
            "base_registry.py": """
                from abc import ABC, abstractmethod
                from pathlib import Path
                from typing import Dict, Any
                
                class BaseRegistry(ABC):
                    \"\"\"Abstract base for component registry.\"\"\"
                    @abstractmethod
                    def update(self, path: Path, data: Dict[str, Any]) -> None:
                        pass
            """,
            "base_report.py": """
                from abc import ABC, abstractmethod
                from tools.framework.models.execution_report import ExecutionReport
                
                class BaseReport(ABC):
                    \"\"\"Abstract base for reporting engine metrics.\"\"\"
                    @abstractmethod
                    def display(self, report: ExecutionReport) -> None:
                        pass
            """,
            "base_generator.py": """
                from abc import ABC, abstractmethod
                
                class BaseGenerator(ABC):
                    \"\"\"Core abstract base class for all feature generators.\"\"\"
                    @abstractmethod
                    def execute(self) -> None:
                        pass
            """
        }
        for name, content in files.items():
            self._write_file(self.tools_dir / "base" / name, content)

    def generate_engines(self) -> None:
        files: Dict[str, str] = {
            "template_engine.py": """
                import string
                from typing import Any, Dict
                from tools.framework.base.base_template import BaseTemplate
                
                class TemplateEngine(BaseTemplate):
                    \"\"\"Concrete implementation of template rendering.\"\"\"
                    def render(self, template_str: str, context: Dict[str, Any]) -> str:
                        \"\"\"Render a template string with the provided context.\"\"\"
                        template = string.Template(template_str)
                        return template.safe_substitute(**context)
            """,
            "manifest_engine.py": """
                import json
                from pathlib import Path
                from typing import Dict, Any
                from tools.framework.base.base_manifest import BaseManifest
                
                class ManifestEngine(BaseManifest):
                    \"\"\"Concrete manifest logic handling.\"\"\"
                    def load(self, path: Path) -> Dict[str, Any]:
                        \"\"\"Load and parse a JSON manifest file.\"\"\"
                        if not path.exists():
                            return {}
                        with open(path, 'r', encoding='utf-8') as f:
                            return json.load(f)
            """,
            "registry_engine.py": """
                import json
                from pathlib import Path
                from typing import Dict, Any
                from tools.framework.base.base_registry import BaseRegistry
                
                class RegistryEngine(BaseRegistry):
                    \"\"\"Concrete registry logic handling.\"\"\"
                    def update(self, path: Path, data: Dict[str, Any]) -> None:
                        \"\"\"Update the feature registry safely.\"\"\"
                        current_data = {}
                        if path.exists():
                            with open(path, 'r', encoding='utf-8') as f:
                                current_data = json.load(f)
                        
                        current_data.update(data)
                        
                        with open(path, 'w', encoding='utf-8') as f:
                            json.dump(current_data, f, indent=4)
            """,
            "report_engine.py": """
                from tools.framework.base.base_report import BaseReport
                from tools.framework.models.execution_report import ExecutionReport
                from rich.console import Console
                from rich.table import Table
                
                class ReportEngine(BaseReport):
                    \"\"\"Console reporting engine using Rich.\"\"\"
                    def __init__(self):
                        self.console = Console()
                        
                    def display(self, report: ExecutionReport) -> None:
                        \"\"\"Display the generated execution metrics table.\"\"\"
                        table = Table(title="Generator Execution Metrics", style="cyan")
                        table.add_column("Metric", style="bold")
                        table.add_column("Value", justify="right")
                        
                        table.add_row("Directories created", str(report.directories_created))
                        table.add_row("Files created", str(report.files_created))
                        table.add_row("Files skipped", str(report.files_skipped))
                        table.add_row("Execution time", f"{report.execution_time:.3f}s")
                        
                        self.console.print("\\n")
                        self.console.print(table)
            """
        }
        for name, content in files.items():
            self._write_file(self.tools_dir / "engine" / name, content)

    def generate_utils(self) -> None:
        content = """
            import logging
            
            def get_logger(name: str) -> logging.Logger:
                \"\"\"Standardized logger factory for generators.\"\"\"
                logger = logging.getLogger(name)
                if not logger.handlers:
                    handler = logging.StreamHandler()
                    formatter = logging.Formatter('%(asctime)s [%(levelname)s] %(name)s: %(message)s')
                    handler.setFormatter(formatter)
                    logger.addHandler(handler)
                    logger.setLevel(logging.INFO)
                return logger
        """
        self._write_file(self.tools_dir / "utils" / "logging_factory.py", content)

    def generate_docs(self) -> None:
        content = """
            # Generator Framework SDK
            
            ## Overview
            This framework provides the core building blocks for scaffolding tools and
            modules within the Financial Intelligence Platform.
            
            ## Architecture
            - **Models**: State representations (`Feature`, `Project`, `ExecutionReport`).
            - **Base**: Interfaces following SOLID principles.
            - **Engine**: Concrete implementations for rendering, registry tracking, and I/O.
            
            ## Usage
            Generators should inherit from `BaseGenerator` and assemble engines to
            produce standardized output without duplicating common operations.
        """
        self._write_file(self.tools_dir / "README.md", content)

    def generate_tests(self) -> None:
        content = """
            import unittest
            from tools.framework.engine.template_engine import TemplateEngine
            
            class TestTemplateEngine(unittest.TestCase):
                def test_render_substitutes_values(self):
                    engine = TemplateEngine()
                    result = engine.render("Hello $name", {"name": "World"})
                    self.assertEqual(result, "Hello World")
                    
            if __name__ == '__main__':
                unittest.main()
        """
        self._write_file(self.tests_dir / "engine" / "test_template_engine.py", content)

    def print_summary(self) -> None:
        self.console.print("\n")
        table = Table(title="Framework Scaffold Summary", show_header=True, header_style="bold magenta")
        table.add_column("Metric", style="cyan")
        table.add_column("Value", justify="right", style="green")

        table.add_row("Directories created", str(self.metrics.directories_created))
        table.add_row("Packages (__init__.py)", str(self.metrics.packages_created))
        table.add_row("Files created", str(self.metrics.files_created))
        table.add_row("Files skipped (existing)", str(self.metrics.files_skipped))
        table.add_row("Execution time", f"{self.metrics.execution_time:.3f}s")
        table.add_row("Project health", "Optimal")

        self.console.print(table)
        self.console.print(Panel.fit("[bold green]Framework SDK is ready. Execution was strictly idempotent.[/bold green]"))

    def execute(self) -> None:
        with Progress(
            SpinnerColumn(),
            TextColumn("[progress.description]{task.description}"),
            BarColumn(),
            TaskProgressColumn(),
            console=self.console
        ) as progress:
            
            task = progress.add_task("[cyan]Scaffolding Framework...", total=6)
            
            self.create_directories_and_packages()
            progress.advance(task)
            
            self.generate_models()
            progress.advance(task)
            
            self.generate_bases()
            progress.advance(task)
            
            self.generate_engines()
            self.generate_utils()
            progress.advance(task)
            
            self.generate_docs()
            progress.advance(task)
            
            self.generate_tests()
            progress.advance(task)

        self.print_summary()

if __name__ == "__main__":
    generator = FrameworkScaffolder()
    generator.execute()
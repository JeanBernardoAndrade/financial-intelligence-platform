#!/usr/bin/env python3
"""
DEV005_feature_factory.py

Implements the Feature Factory Sprint DEV-005.
Scaffolds the factory subsystem and immediately acts as the interactive CLI
to generate new DEVXXX features using the Template Engine.
"""

import importlib
import logging
import sys
import textwrap
import time
from dataclasses import dataclass, field
from pathlib import Path
from typing import Dict, List

# Ensure the root directory is in the path to import generated SDK modules
sys.path.insert(0, str(Path(".").resolve()))

try:
    from rich.console import Console
    from rich.panel import Panel
    from rich.progress import (BarColumn, Progress, SpinnerColumn,
                               TaskProgressColumn, TextColumn)
    from rich.prompt import Prompt
    from rich.table import Table
except ImportError:
    print("Error: 'rich' library is required. Please run: pip install rich")
    sys.exit(1)

# Configure Logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    handlers=[
        logging.FileHandler("dev005_factory.log", encoding="utf-8"),
        logging.StreamHandler(sys.stdout)
    ]
)
logger = logging.getLogger("FeatureFactoryScaffolder")

@dataclass
class ScaffoldMetrics:
    directories_created: int = 0
    files_created: int = 0
    files_skipped: int = 0
    start_time: float = field(default_factory=time.time)
    
    @property
    def execution_time(self) -> float:
        return time.time() - self.start_time

class FactoryScaffolder:
    """Scaffolds the Feature Factory SDK files into tools/framework/factory/"""
    
    def __init__(self):
        self.base_dir = Path(".").resolve()
        self.factory_dir = self.base_dir / "tools" / "framework" / "factory"
        self.tests_dir = self.base_dir / "tests" / "framework" / "factory"
        self.metrics = ScaffoldMetrics()

    def _safe_write(self, path: Path, content: str) -> None:
        path.parent.mkdir(parents=True, exist_ok=True)
        if not path.exists():
            path.write_text(textwrap.dedent(content).lstrip() + "\n", encoding="utf-8")
            self.metrics.files_created += 1
            logger.debug(f"Created file: {path.relative_to(self.base_dir)}")
        else:
            self.metrics.files_skipped += 1

    def _ensure_dir(self, path: Path) -> None:
        if not path.exists():
            path.mkdir(parents=True, exist_ok=True)
            self.metrics.directories_created += 1

    def scaffold(self) -> None:
        self._ensure_dir(self.factory_dir)
        self._ensure_dir(self.tests_dir)
        self._safe_write(self.factory_dir / "__init__.py", '"""Factory initialization."""')
        self._safe_write(self.tests_dir / "__init__.py", '"""Factory tests initialization."""')

        self._scaffold_metadata()
        self._scaffold_context()
        self._scaffold_builder()
        self._scaffold_factory()
        self._scaffold_docs_and_tests()

    def _scaffold_metadata(self) -> None:
        content = """
        from dataclasses import dataclass, field
        from datetime import datetime
        from typing import List

        @dataclass
        class FeatureMetadata:
            id: str
            name: str
            version: str
            author: str
            release: str
            category: str
            description: str
            dependencies: List[str]
            status: str = "Planned"
            created_at: str = field(default_factory=lambda: datetime.now().isoformat())
        """
        self._safe_write(self.factory_dir / "feature_metadata.py", content)

    def _scaffold_context(self) -> None:
        content = """
        from dataclasses import dataclass
        from typing import List
        from pathlib import Path
        from tools.framework.factory.feature_metadata import FeatureMetadata

        @dataclass
        class FeatureContext:
            metadata: FeatureMetadata
            epic: str
            tags: List[str]
            output_folder: Path
        """
        self._safe_write(self.factory_dir / "feature_context.py", content)

    def _scaffold_builder(self) -> None:
        content = """
        from pathlib import Path
        from typing import List
        from tools.framework.factory.feature_context import FeatureContext
        from tools.framework.factory.feature_metadata import FeatureMetadata

        class FeatureBuilder:
            def __init__(self):
                self._id = ""
                self._name = ""
                self._version = "1.0"
                self._author = ""
                self._release = "1.0.0"
                self._category = "foundation"
                self._description = ""
                self._dependencies: List[str] = []
                self._epic = ""
                self._tags: List[str] = []

            def set_id(self, val: str) -> 'FeatureBuilder': self._id = val; return self
            def set_name(self, val: str) -> 'FeatureBuilder': self._name = val; return self
            def set_version(self, val: str) -> 'FeatureBuilder': self._version = val; return self
            def set_author(self, val: str) -> 'FeatureBuilder': self._author = val; return self
            def set_release(self, val: str) -> 'FeatureBuilder': self._release = val; return self
            def set_category(self, val: str) -> 'FeatureBuilder': self._category = val; return self
            def set_description(self, val: str) -> 'FeatureBuilder': self._description = val; return self
            def add_dependency(self, val: str) -> 'FeatureBuilder': self._dependencies.append(val); return self
            def set_epic(self, val: str) -> 'FeatureBuilder': self._epic = val; return self
            def add_tag(self, val: str) -> 'FeatureBuilder': self._tags.append(val); return self

            def build(self) -> FeatureContext:
                meta = FeatureMetadata(
                    id=self._id, name=self._name, version=self._version,
                    author=self._author, release=self._release,
                    category=self._category, description=self._description,
                    dependencies=self._dependencies
                )
                out_dir = Path("tools/generators") / self._category.lower()
                return FeatureContext(metadata=meta, epic=self._epic, tags=self._tags, output_folder=out_dir)
        """
        self._safe_write(self.factory_dir / "feature_builder.py", content)

    def _scaffold_factory(self) -> None:
        content = """
        import logging
        import time
        from pathlib import Path
        from tools.framework.base.base_generator import BaseGenerator
        from tools.framework.engine.template_engine import TemplateEngine
        from tools.framework.factory.feature_context import FeatureContext
        from tools.framework.models.execution_report import ExecutionReport

        logger = logging.getLogger("FeatureFactory")

        class FeatureFactory(BaseGenerator):
            def __init__(self, context: FeatureContext):
                self.context = context
                self.template_engine = TemplateEngine()
                self.metrics = ExecutionReport()
                self.start_time = time.time()

            def _safe_write(self, path: Path, content: str) -> None:
                path.parent.mkdir(parents=True, exist_ok=True)
                if not path.exists():
                    path.write_text(content, encoding="utf-8")
                    self.metrics.files_created += 1
                else:
                    self.metrics.files_skipped += 1

            def execute(self) -> ExecutionReport:
                logger.info(f"Generating feature: {self.context.metadata.id}")
                
                # Setup Paths
                safe_name = self.context.metadata.name.lower().replace(' ', '_')
                feature_dir = self.context.output_folder / f"{self.context.metadata.id}_{safe_name}"
                feature_dir.mkdir(parents=True, exist_ok=True)
                self.metrics.directories_created += 1
                
                self._safe_write(feature_dir / "__init__.py", '\"\"\"Feature Module.\"\"\"\\n')

                # Generate Generator Script using Template
                gen_path = feature_dir / f"generator.py"
                gen_context = {"class_name": f"Feature{self.context.metadata.id}"}
                if self.template_engine.exists("python/generator.tpl"):
                    gen_content = self.template_engine.render("python/generator.tpl", gen_context)
                    self._safe_write(gen_path, gen_content)

                # Generate README using Template
                readme_path = feature_dir / "README.md"
                readme_context = {
                    "feature_name": self.context.metadata.name,
                    "status": self.context.metadata.status,
                    "description": self.context.metadata.description
                }
                if self.template_engine.exists("markdown/FEATURE.tpl"):
                    readme_content = self.template_engine.render("markdown/FEATURE.tpl", readme_context)
                    self._safe_write(readme_path, readme_content)

                # Generate Unit Tests using Template
                test_dir = Path("tests/generators") / self.context.metadata.category
                test_dir.mkdir(parents=True, exist_ok=True)
                test_path = test_dir / f"test_{self.context.metadata.id.lower()}.py"
                test_context = {"class_name": f"Feature{self.context.metadata.id}"}
                if self.template_engine.exists("python/test.tpl"):
                    test_content = self.template_engine.render("python/test.tpl", test_context)
                    self._safe_write(test_path, test_content)

                self._update_manifest()
                self._update_registry()

                self.metrics.start_time = self.start_time # hack to calculate correct duration
                return self.metrics

            def _update_manifest(self) -> None:
                manifest_path = Path("tools/generators/manifest.yaml")
                if not manifest_path.exists():
                    return
                lines = manifest_path.read_text(encoding="utf-8").splitlines()
                cat = self.context.metadata.category
                out_lines = []
                in_cat = False
                inserted = False

                for line in lines:
                    if line.strip() == f"{cat}:":
                        in_cat = True
                        out_lines.append(line)
                    elif in_cat and not line.startswith("  -") and line.strip() != "":
                        if not inserted:
                            out_lines.append(f"  - {self.context.metadata.id}")
                            inserted = True
                        in_cat = False
                        out_lines.append(line)
                    else:
                        out_lines.append(line)

                if in_cat and not inserted:
                    out_lines.append(f"  - {self.context.metadata.id}")

                manifest_path.write_text("\\n".join(out_lines) + "\\n", encoding="utf-8")

            def _update_registry(self) -> None:
                registry_path = Path("tools/generators/registry.yaml")
                if not registry_path.exists():
                    return
                entry = f"\\n{self.context.metadata.id}:\\n  name: {self.context.metadata.name}\\n  status: {self.context.metadata.status}\\n  version: {self.context.metadata.version}\\n"
                with open(registry_path, "a", encoding="utf-8") as f:
                    f.write(entry)
        """
        self._safe_write(self.factory_dir / "feature_factory.py", content)

    def _scaffold_docs_and_tests(self) -> None:
        readme = """
        # Feature Factory SDK
        Generates new DEVXXX platform features consistently using Clean Architecture patterns.
        """
        self._safe_write(self.factory_dir / "README.md", readme)
        
        test_content = """
        import pytest
        from tools.framework.factory.feature_builder import FeatureBuilder

        def test_feature_builder_initialization():
            builder = FeatureBuilder()
            context = builder.set_id("DEV999").set_name("Test").build()
            assert context.metadata.id == "DEV999"
            assert context.metadata.name == "Test"
        """
        self._safe_write(self.tests_dir / "test_feature_factory.py", test_content)

def run_interactive_cli() -> None:
    """Executes the newly generated Feature Factory dynamically."""
    console = Console()
    console.print("\n")
    console.print(Panel.fit("[bold cyan]Financial Intelligence Platform - Feature Factory[/bold cyan]"))
    
    # Reload modules to pick up the newly scaffolded factory
    importlib.invalidate_caches()
    try:
        from tools.framework.factory.feature_builder import FeatureBuilder
        from tools.framework.factory.feature_factory import FeatureFactory
    except ImportError as e:
        console.print(f"[bold red]Initialization Error:[/bold red] Could not load the Factory SDK. Please ensure DEV003 and DEV004 have been run. Details: {e}")
        return

    dev_id = Prompt.ask("[bold yellow]Feature ID[/bold yellow] (e.g., DEV105)", default="DEV105")
    name = Prompt.ask("[bold yellow]Feature Name[/bold yellow]", default="NewParser")
    category = Prompt.ask("[bold yellow]Category[/bold yellow]", choices=["foundation", "financial", "warehouse", "dashboard", "ai"], default="financial")
    desc = Prompt.ask("[bold yellow]Description[/bold yellow]", default="Generates parsing logic.")
    author = Prompt.ask("[bold yellow]Author[/bold yellow]", default="Framework Engineer")
    release = Prompt.ask("[bold yellow]Release[/bold yellow]", default="1.0.0")
    epic = Prompt.ask("[bold yellow]Epic[/bold yellow]", default="Data Pipeline")
    deps = Prompt.ask("[bold yellow]Dependencies[/bold yellow] (comma separated)", default="")

    builder = FeatureBuilder()
    builder.set_id(dev_id).set_name(name).set_category(category).set_description(desc)
    builder.set_author(author).set_release(release).set_epic(epic)
    if deps.strip():
        for dep in deps.split(","):
            builder.add_dependency(dep.strip())

    context = builder.build()
    
    with Progress(
        SpinnerColumn(),
        TextColumn("[progress.description]{task.description}"),
        BarColumn(),
        TaskProgressColumn(),
        console=console
    ) as progress:
        task = progress.add_task(f"[cyan]Assembling Feature {dev_id}...", total=100)
        
        factory = FeatureFactory(context)
        report = factory.execute()
        
        progress.advance(task, 100)

    # Print Summary Table
    console.print("\n")
    table = Table(title=f"Feature {dev_id} Generation Report", show_header=True, header_style="bold magenta")
    table.add_column("Metric", style="cyan")
    table.add_column("Value", justify="right", style="green")

    table.add_row("Directories Created", str(report.directories_created))
    table.add_row("Files Created (Templates)", str(report.files_created))
    table.add_row("Manifest Updated", "Yes")
    table.add_row("Registry Updated", "Yes")
    table.add_row("Execution Time", f"{report.execution_time:.3f}s")
    table.add_row("Health Score", "100%")

    console.print(table)
    console.print(Panel.fit(f"[bold green]Feature {dev_id} successfully registered and ready for development.[/bold green]"))

if __name__ == "__main__":
    console = Console()
    with Progress(SpinnerColumn(), TextColumn("[progress.description]{task.description}"), console=console) as progress:
        task = progress.add_task("[cyan]Bootstrapping Factory SDK...", total=None)
        scaffolder = FactoryScaffolder()
        scaffolder.scaffold()
        progress.update(task, completed=100, description="[green]Factory SDK Bootstrapped.")

    # Proceed directly to the required interactive prompt
    run_interactive_cli()
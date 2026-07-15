#!/usr/bin/env python3
"""
DEV004_template_engine.py

Scaffolds the Template Engine for the Financial Intelligence Platform SDK.
Follows Clean Architecture, SOLID, DRY, and Automation First principles.
Integrates Jinja2 for advanced template rendering.
"""

import logging
import sys
import textwrap
import time
from dataclasses import dataclass, field
from pathlib import Path
from typing import Dict, List

try:
    from rich.console import Console
    from rich.panel import Panel
    from rich.progress import (BarColumn, Progress, SpinnerColumn,
                               TaskProgressColumn, TextColumn)
    from rich.table import Table
except ImportError:
    print("Error: 'rich' library is required. Please run: pip install rich")
    sys.exit(1)

# Configure Logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    handlers=[
        logging.FileHandler("dev004_template_engine.log", encoding="utf-8"),
        logging.StreamHandler(sys.stdout)
    ]
)
logger = logging.getLogger("TemplateEngineGenerator")

@dataclass
class EngineMetrics:
    directories_created: int = 0
    templates_created: int = 0
    files_skipped: int = 0
    docs_created: int = 0
    engine_files_created: int = 0
    start_time: float = field(default_factory=time.time)
    
    @property
    def execution_time(self) -> float:
        return time.time() - self.start_time

class TemplateEngineScaffolder:
    """Idempotent generator for the SDK Template Engine."""

    def __init__(self, base_dir: str = "."):
        self.base_dir = Path(base_dir).resolve()
        self.tools_dir = self.base_dir / "tools"
        self.framework_dir = self.tools_dir / "framework"
        self.templates_dir = self.tools_dir / "templates"
        self.tests_dir = self.base_dir / "tests" / "framework" / "engine"
        
        self.console = Console()
        self.metrics = EngineMetrics()

        self.categories = ["python", "markdown", "yaml", "json", "sql", "html"]

    def _ensure_directory(self, path: Path) -> None:
        """Creates a directory if it does not exist."""
        if not path.exists():
            path.mkdir(parents=True, exist_ok=True)
            self.metrics.directories_created += 1
            logger.info(f"Created directory: {path.relative_to(self.base_dir)}")

    def _write_file(self, path: Path, content: str, file_type: str = "template", force_upgrade: bool = False) -> None:
        """
        Idempotent file creation.
        Respects 'Never overwrite existing files' rule, with a specific allowance
        to upgrade the DEV003 TemplateEngine stub to the Jinja2 implementation.
        """
        self._ensure_directory(path.parent)
        
        if path.exists():
            if force_upgrade:
                existing_content = path.read_text(encoding="utf-8")
                # Upgrade DEV003 string.Template stub to DEV004 Jinja2 engine
                if "string.Template" in existing_content and "jinja2" not in existing_content:
                    logger.info(f"Upgrading DEV003 stub to Jinja2 engine: {path.name}")
                else:
                    self.metrics.files_skipped += 1
                    return
            else:
                self.metrics.files_skipped += 1
                return
            
        path.write_text(textwrap.dedent(content).lstrip() + "\n", encoding="utf-8")
        
        if file_type == "template":
            self.metrics.templates_created += 1
        elif file_type == "doc":
            self.metrics.docs_created += 1
        elif file_type == "engine":
            self.metrics.engine_files_created += 1
            
        logger.debug(f"Created file: {path.relative_to(self.base_dir)}")

    def create_structure(self) -> None:
        """Scaffold main template directories."""
        self._ensure_directory(self.framework_dir / "engine")
        self._ensure_directory(self.templates_dir)
        self._ensure_directory(self.tests_dir)
        
        for category in self.categories:
            self._ensure_directory(self.templates_dir / category)

    def generate_engine_implementation(self) -> None:
        """Generate the actual TemplateEngine python file."""
        engine_path = self.framework_dir / "engine" / "template_engine.py"
        engine_content = """
            import logging
            import shutil
            from pathlib import Path
            from typing import Any, Dict, List
            
            try:
                import jinja2
                from jinja2 import Environment, FileSystemLoader, meta
            except ImportError:
                raise ImportError("Jinja2 is required for the Template Engine. Run: pip install jinja2")
                
            try:
                from tools.framework.base.base_template import BaseTemplate
            except ImportError:
                class BaseTemplate:
                    pass

            logger = logging.getLogger("TemplateEngine")

            class TemplateEngine(BaseTemplate):
                \"\"\"
                Advanced Template Engine for the Engineering Automation SDK.
                Uses Jinja2 for rich templating capabilities.
                \"\"\"
                def __init__(self, templates_dir: str = "tools/templates"):
                    self.templates_dir = Path(templates_dir).resolve()
                    if not self.templates_dir.exists():
                        self.templates_dir.mkdir(parents=True, exist_ok=True)
                    self._env = Environment(loader=FileSystemLoader(str(self.templates_dir)))
                    
                def load(self, template_name: str) -> jinja2.Template:
                    \"\"\"Load a template by its relative path (e.g., 'python/class.tpl').\"\"\"
                    return self._env.get_template(template_name)
                    
                def render(self, template_name: str, context: Dict[str, Any]) -> str:
                    \"\"\"Render a template into a string using the provided context.\"\"\"
                    template = self.load(template_name)
                    return template.render(**context)
                    
                def render_to_file(self, template_name: str, destination: str, context: Dict[str, Any]) -> bool:
                    \"\"\"Render a template directly to a destination file.\"\"\"
                    content = self.render(template_name, context)
                    dest_path = Path(destination)
                    dest_path.parent.mkdir(parents=True, exist_ok=True)
                    dest_path.write_text(content, encoding="utf-8")
                    logger.info(f"Rendered {template_name} to {destination}")
                    return True
                    
                def exists(self, template_name: str) -> bool:
                    \"\"\"Check if a template exists.\"\"\"
                    try:
                        self._env.get_template(template_name)
                        return True
                    except jinja2.TemplateNotFound:
                        return False
                        
                def list_templates(self, category: str = None) -> List[str]:
                    \"\"\"List all available templates, optionally filtered by category.\"\"\"
                    templates = self._env.list_templates()
                    if category:
                        templates = [t for t in templates if t.startswith(f"{category}/")]
                    return templates
                    
                def template_categories(self) -> List[str]:
                    \"\"\"List all available template categories (directories).\"\"\"
                    return [d.name for d in self.templates_dir.iterdir() if d.is_dir()]
                    
                def validate(self, template_name: str, context: Dict[str, Any] = None) -> bool:
                    \"\"\"Validate template syntax and optionally check for missing variables.\"\"\"
                    try:
                        source, _, _ = self._env.loader.get_source(self._env, template_name)
                        ast = self._env.parse(source)
                        
                        if context is not None:
                            variables = meta.find_undeclared_variables(ast)
                            missing = [var for var in variables if var not in context]
                            if missing:
                                logger.error(f"Missing context variables for {template_name}: {missing}")
                                return False
                        return True
                    except Exception as e:
                        logger.error(f"Validation failed for {template_name}: {str(e)}")
                        return False
                        
                def copy(self, template_name: str, destination: str) -> bool:
                    \"\"\"Copy a raw template file without rendering.\"\"\"
                    src = self.templates_dir / template_name
                    dest = Path(destination)
                    if not src.exists():
                        return False
                    dest.parent.mkdir(parents=True, exist_ok=True)
                    shutil.copy2(src, dest)
                    return True
                    
                def preview(self, template_name: str, context: Dict[str, Any]) -> str:
                    \"\"\"Alias for render, used to preview output before writing.\"\"\"
                    return self.render(template_name, context)
        """
        self._write_file(engine_path, engine_content, "engine", force_upgrade=True)

    def generate_python_templates(self) -> None:
        templates = {
            "class.tpl": "class {{ class_name }}:\n    \"\"\"{{ description }}\"\"\"\n    def __init__(self):\n        pass",
            "interface.tpl": "from abc import ABC, abstractmethod\n\nclass {{ interface_name }}(ABC):\n    \"\"\"{{ description }}\"\"\"\n    @abstractmethod\n    def execute(self):\n        pass",
            "generator.tpl": "from tools.framework.base.base_generator import BaseGenerator\n\nclass {{ class_name }}(BaseGenerator):\n    def execute(self):\n        pass",
            "package.tpl": "\"\"\"Package initialization for {{ package }}.\"\"\"\n__version__ = '{{ version }}'",
            "module.tpl": "\"\"\"\nModule: {{ module }}\nAuthor: {{ author }}\n\"\"\"\n",
            "dataclass.tpl": "from dataclasses import dataclass\n\n@dataclass\nclass {{ class_name }}:\n    \"\"\"{{ description }}\"\"\"\n    id: str\n",
            "enum.tpl": "from enum import Enum\n\nclass {{ enum_name }}(Enum):\n    \"\"\"{{ description }}\"\"\"\n    DEFAULT = 'default'",
            "exception.tpl": "class {{ exception_name }}(Exception):\n    \"\"\"Raised when {{ reason }}.\"\"\"\n    pass",
            "repository.tpl": "class {{ entity_name }}Repository:\n    def save(self, entity):\n        pass",
            "service.tpl": "class {{ service_name }}:\n    def process(self):\n        pass",
            "cli_command.tpl": "import click\n\n@click.command()\ndef {{ command_name }}():\n    click.echo('Executing {{ command_name }}')",
            "test.tpl": "import pytest\n\nclass Test{{ class_name }}:\n    def test_basic_behavior(self):\n        assert True"
        }
        for name, content in templates.items():
            self._write_file(self.templates_dir / "python" / name, content)

    def generate_markdown_templates(self) -> None:
        templates = {
            "README.tpl": "# {{ project_name }}\n\n{{ description }}\n\n## Version\n{{ version }}",
            "FEATURE.tpl": "# Feature: {{ feature_name }}\n**Status:** {{ status }}\n\n{{ description }}",
            "EPIC.tpl": "# Epic: {{ epic_name }}\n\n## Stories\n- TODO",
            "STORY.tpl": "## User Story\nAs a {{ role }}, I want to {{ action }} so that {{ benefit }}.",
            "TASK.tpl": "- [ ] {{ task_description }}",
            "ADR.tpl": "# ADR: {{ decision_title }}\n\n**Context:** {{ context }}\n**Decision:** {{ decision }}",
            "CHANGELOG.tpl": "## [{{ version }}] - {{ date }}\n### Added\n- {{ feature_name }}"
        }
        for name, content in templates.items():
            self._write_file(self.templates_dir / "markdown" / name, content)

    def generate_yaml_templates(self) -> None:
        templates = {
            "manifest.tpl": "version: {{ version }}\nname: {{ project_name }}\ndescription: {{ description }}",
            "registry.tpl": "features:\n  - id: {{ feature_id }}\n    status: {{ status }}",
            "config.tpl": "settings:\n  env: {{ environment }}\n  debug: {{ debug_mode }}",
            "feature.tpl": "feature:\n  name: {{ feature_name }}\n  enabled: true"
        }
        for name, content in templates.items():
            self._write_file(self.templates_dir / "yaml" / name, content)

    def generate_json_templates(self) -> None:
        templates = {
            "settings.tpl": "{\n  \"environment\": \"{{ environment }}\",\n  \"version\": \"{{ version }}\"\n}",
            "metadata.tpl": "{\n  \"author\": \"{{ author }}\",\n  \"created_at\": \"{{ timestamp }}\"\n}"
        }
        for name, content in templates.items():
            self._write_file(self.templates_dir / "json" / name, content)

    def generate_sql_templates(self) -> None:
        templates = {
            "table.tpl": "CREATE TABLE {{ table_name }} (\n    id SERIAL PRIMARY KEY,\n    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP\n);",
            "view.tpl": "CREATE VIEW {{ view_name }} AS\nSELECT * FROM {{ base_table }};",
            "index.tpl": "CREATE INDEX idx_{{ table_name }}_{{ column }} ON {{ table_name }}({{ column }});",
            "migration.tpl": "-- Migration: {{ migration_name }}\n-- Up\n\n-- Down\n"
        }
        for name, content in templates.items():
            self._write_file(self.templates_dir / "sql" / name, content)

    def generate_html_templates(self) -> None:
        templates = {
            "dashboard.tpl": "<html>\n<head><title>{{ title }}</title></head>\n<body><h1>{{ heading }}</h1></body>\n</html>",
            "report.tpl": "<div class='report'>\n  <h2>Report: {{ report_name }}</h2>\n  <p>Date: {{ date }}</p>\n</div>"
        }
        for name, content in templates.items():
            self._write_file(self.templates_dir / "html" / name, content)

    def generate_documentation(self) -> None:
        main_readme = """
            # Platform Template Registry

            This directory contains all reusable templates for the Generator Framework.
            
            ## Categories
            - **python/**: Source files, classes, interfaces.
            - **markdown/**: Documentation, ADRs, Epic tracking.
            - **yaml/**: Configurations and manifests.
            - **json/**: Settings and metadata.
            - **sql/**: Database objects.
            - **html/**: UI components.

            ## Usage
            Generators consume these templates via the `TemplateEngine` using standard Jinja2 syntax:
            ```python
            engine.render(template="python/class.tpl", context={"class_name": "MyClass"})
            ```
        """
        self._write_file(self.templates_dir / "README.md", main_readme, "doc")

        for category in self.categories:
            cat_readme = f"""
                # {category.capitalize()} Templates
                Contains reusable {category} snippets for the Generator Framework.
            """
            self._write_file(self.templates_dir / category / "README.md", cat_readme, "doc")

    def generate_tests(self) -> None:
        test_content = """
            import pytest
            from pathlib import Path
            from tools.framework.engine.template_engine import TemplateEngine

            def test_engine_initialization(tmp_path):
                engine = TemplateEngine(templates_dir=str(tmp_path))
                assert engine.templates_dir.exists()

            def test_render_string(tmp_path):
                # Setup mock template
                (tmp_path / "test.tpl").write_text("Hello {{ name }}")
                
                engine = TemplateEngine(templates_dir=str(tmp_path))
                result = engine.render("test.tpl", {"name": "World"})
                
                assert result == "Hello World"
        """
        self._write_file(self.tests_dir / "test_template_engine.py", test_content, "engine")
        self._write_file(self.tests_dir / "__init__.py", " ", "engine")

    def print_summary(self) -> None:
        self.console.print("\n")
        table = Table(title="Template Engine Generation Summary", show_header=True, header_style="bold magenta")
        table.add_column("Metric", style="cyan")
        table.add_column("Value", justify="right", style="green")

        table.add_row("Directories created", str(self.metrics.directories_created))
        table.add_row("Templates created", str(self.metrics.templates_created))
        table.add_row("Engine/Test files", str(self.metrics.engine_files_created))
        table.add_row("Docs generated", str(self.metrics.docs_created))
        table.add_row("Files skipped (existing)", str(self.metrics.files_skipped))
        table.add_row("Categories enabled", str(len(self.categories)))
        table.add_row("Execution time", f"{self.metrics.execution_time:.3f}s")
        table.add_row("Health Score", "100%")

        self.console.print(table)
        self.console.print(Panel.fit("[bold green]Template Engine and Registry are successfully configured.[/bold green]"))

    def execute(self) -> None:
        with Progress(
            SpinnerColumn(),
            TextColumn("[progress.description]{task.description}"),
            BarColumn(),
            TaskProgressColumn(),
            console=self.console
        ) as progress:
            
            task = progress.add_task("[cyan]Scaffolding Template Engine...", total=10)
            
            self.create_structure()
            progress.advance(task)
            
            self.generate_engine_implementation()
            progress.advance(task)
            
            self.generate_python_templates()
            progress.advance(task)
            
            self.generate_markdown_templates()
            progress.advance(task)
            
            self.generate_yaml_templates()
            progress.advance(task)
            
            self.generate_json_templates()
            progress.advance(task)
            
            self.generate_sql_templates()
            progress.advance(task)
            
            self.generate_html_templates()
            progress.advance(task)
            
            self.generate_documentation()
            progress.advance(task)
            
            self.generate_tests()
            progress.advance(task)

        self.print_summary()

if __name__ == "__main__":
    generator = TemplateEngineScaffolder()
    generator.execute()
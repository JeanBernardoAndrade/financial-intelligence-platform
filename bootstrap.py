#!/usr/bin/env python3
"""
Financial Intelligence Platform - Project Bootstrapper

This script automates the initial creation and maintenance of the project's
directory structure and core files. It is strictly idempotent; running it 
multiple times will safely create missing assets without overwriting existing work.

Requirements:
    - Python 3.12+
    - rich (pip install rich)
"""

import logging
from pathlib import Path
from typing import Dict, List
from dataclasses import dataclass, field

# Third-party imports for enhanced terminal UI
from rich.console import Console
from rich.table import Table
from rich.theme import Theme

# Setup logging configuration
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    handlers=[logging.FileHandler("bootstrap.log", mode="a"), logging.StreamHandler()],
)
logger = logging.getLogger("bootstrap")

# Custom Rich Theme for consistent brand alignment
custom_theme = Theme({
    "info": "cyan",
    "success": "green bold",
    "warning": "yellow bold",
    "error": "red bold",
    "header": "magenta bold",
})
console = Console(theme=custom_theme)


@dataclass
class BootstrapperConfig:
    """Configuration class for target directories and files to bootstrap."""
    
    # Root paths relative to the project root
    project_root: Path = field(default_factory=lambda: Path(__file__).resolve().parents[2])

    # Directives for directory creation
    directories_to_create: List[str] = field(
        default_factory=lambda: [
            ".github",
            ".github/ISSUE_TEMPLATE",
            ".github/workflows",
            "automation",
            "automation/backlog",
            "automation/backlog/epics",
            "automation/backlog/features",
            "automation/backlog/stories",
            "automation/backlog/tasks",
            "automation/config",
            "automation/templates",
            "automation/scripts",
            "docker",
            "docs",
            "docs/adr",
            "docs/api",
            "docs/architecture",
            "docs/bootstrap",
            "docs/product",
            "docs/user-guide",
            "scripts",
            "src",
            "src/application",
            "src/domain",
            "src/infrastructure",
            "src/parser",
            "src/normalization",
            "src/mapping",
            "src/validation",
            "src/warehouse",
            "src/analytics",
            "src/dashboard",
            "tests",
        ]
    )

    # Core files to seed with default content if missing
    core_files: Dict[str, str] = field(
        default_factory=lambda: {
            "README.md": (
                "# Financial Intelligence Platform\n\n"
                "Enterprise financial data processing, normalization, and analytics pipeline.\n"
            ),
            "LICENSE": (
                "Copyright (c) 2026 Financial Intelligence Platform. All rights reserved.\n"
            ),
            "CHANGELOG.md": (
                "# Changelog\n\n"
                "All notable changes to this project will be documented in this file.\n"
            ),
            ".gitignore": (
                "# Byte-compiled / optimized / DLL files\n__pycache__/\n*.py[cod]\n"
                "*$py.class\n\n# Environments\n.env\n.venv/\nenv/\nvenv/\n\n"
                "# IDEs\n.vscode/\n.idea/\n"
            ),
            "pyproject.toml": (
                "[project]\n"
                'name = "financial-intelligence-platform"\n'
                'version = "0.1.0"\n'
                'description = "High-performance financial ETL and analytics system"\n'
                'requires-python = ">=3.12"\n'
            ),
        }
    )


class BootstrapCommand:
    """
    Handles project directory structure and file initialization.
    Designed with SOLID/Idempotency principles.
    """

    def __init__(self, config: BootstrapperConfig) -> None:
        self.config = config
        self.results: Dict[str, str] = {}

    def create_directories(self) -> None:
        """Creates target directories if they do not exist and initializes Python packages."""
        console.print("[info]Initializing directory structure...[/info]")
        
        for rel_path in self.config.directories_to_create:
            dir_path = self.config.project_root / rel_path
            
            try:
                if not dir_path.exists():
                    dir_path.mkdir(parents=True, exist_ok=True)
                    logger.info(f"Created directory: {rel_path}")
                    self.results[rel_path] = "Created"
                else:
                    logger.debug(f"Directory already exists: {rel_path}")
                    self.results[rel_path] = "Skipped (Exists)"
                
                # Check and self-heal Python packages with __init__.py files
                if rel_path.startswith("src") or rel_path.startswith("tests") or rel_path.startswith("automation"):
                    init_file_path = dir_path / "__init__.py"
                    self.create_file_if_not_exists(init_file_path, '"""Package Initialization Module"""\n')
            
            except Exception as e:
                logger.error(f"Failed to create directory {rel_path}: {e}")
                self.results[rel_path] = f"Error: {e}"

    def create_file_if_not_exists(self, file_path: Path, default_content: str) -> None:
        """
        Creates a file with default content only if it does not already exist.
        
        Args:
            file_path: Absolute Path object representing the target file.
            default_content: Pre-defined string templates to write on new creation.
        """
        relative_display_path = file_path.relative_to(self.config.project_root)
        
        try:
            if not file_path.exists():
                file_path.write_text(default_content, encoding="utf-8")
                logger.info(f"Created file: {relative_display_path}")
                self.results[str(relative_display_path)] = "Created"
            else:
                logger.debug(f"File already exists: {relative_display_path}")
                # Ensure we don't overwrite user changes if logged in overall summary
                if str(relative_display_path) not in self.results:
                    self.results[str(relative_display_path)] = "Skipped (Exists)"
        except Exception as e:
            logger.error(f"Failed to create file {relative_display_path}: {e}")
            self.results[str(relative_display_path)] = f"Error: {e}"

    def create_files(self) -> None:
        """Sequences target configuration file creation in the project root."""
        console.print("[info]Initializing core workspace files...[/info]")
        
        for filename, content in self.config.core_files.items():
            file_path = self.config.project_root / filename
            self.create_file_if_not_exists(file_path, content)

    def print_summary(self) -> None:
        """Renders an interactive Rich summary table showcasing execution statistics."""
        table = Table(
            title="Bootstrap Workspace Initialization Summary", 
            header_style="header",
            show_lines=True
        )
        
        table.add_column("Asset Path / Identifier", justify="left", style="cyan")
        table.add_column("Operation Status", justify="center")

        for path, status in sorted(self.results.items()):
            if "Created" in status:
                status_formatted = f"[success]{status}[/success]"
            elif "Skipped" in status:
                status_formatted = f"[warning]{status}[/warning]"
            else:
                status_formatted = f"[error]{status}[/error]"
            
            table.add_row(path, status_formatted)

        console.print("\n")
        console.print(table)
        console.print("[success]✓ Project initialization verification process complete![/success]\n")

    def execute(self) -> None:
        """Core command runner workflow orchestrating bootstrap phases."""
        console.print("[header]🚀 Initiating Project Bootstrap Pipeline...[/header]\n")
        
        self.create_directories()
        self.create_files()
        self.print_summary()


if __name__ == "__main__":
    # Instantiates configuration and starts the bootstrapper engine safely
    bootstrap_config = BootstrapperConfig()
    command = BootstrapCommand(config=bootstrap_config)
    command.execute()
#!/usr/bin/env python3
"""
DEV000A_platform_readiness.py

Platform Readiness Audit for the Financial Intelligence Platform.
Performs a read-only technical audit, validates architecture,
calculates a readiness score, and generates JSON, HTML, and Markdown reports.
"""

import json
import logging
import sys
import time
from dataclasses import asdict, dataclass, field
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, List, Tuple

try:
    import yaml
except ImportError:
    print("Error: 'PyYAML' library is required. Please run: pip install pyyaml")
    sys.exit(1)

try:
    from rich.console import Console
    from rich.panel import Panel
    from rich.progress import (BarColumn, Progress, SpinnerColumn,
                               TaskProgressColumn, TextColumn)
    from rich.table import Table
    from rich.text import Text
except ImportError:
    print("Error: 'rich' library is required. Please run: pip install rich")
    sys.exit(1)


# Configure Logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    handlers=[
        logging.FileHandler("dev000a_audit.log", encoding="utf-8"),
    ]
)
logger = logging.getLogger("PlatformAuditor")


@dataclass
class Issue:
    severity: str  # Critical, High, Medium, Low
    category: str
    description: str
    recommendation: str

@dataclass
class CategoryScore:
    name: str
    score: int
    max_score: int

@dataclass
class AuditResult:
    timestamp: str
    project_root: str
    total_score: int = 0
    max_score: int = 100
    verdict: str = ""
    categories: List[CategoryScore] = field(default_factory=list)
    issues: List[Issue] = field(default_factory=list)
    execution_time: float = 0.0

class PlatformAuditor:
    """Executes the technical audit and calculates the Platform Readiness Score."""

    def __init__(self, base_dir: str = "."):
        self.base_dir = Path(base_dir).resolve()
        self.console = Console()
        self.result = AuditResult(
            timestamp=datetime.now().isoformat(),
            project_root=str(self.base_dir)
        )
        self.start_time = time.time()
        
        # Scoring Weights
        self.weights = {
            "Architecture": 20,
            "Framework": 20,
            "Documentation": 10,
            "Templates": 10,
            "Generators": 10,
            "Kernel": 10,
            "Configuration": 10,
            "Tests": 10
        }
        
        self.scores: Dict[str, int] = {k: 0 for k in self.weights.keys()}

    def add_issue(self, severity: str, category: str, description: str, recommendation: str):
        self.result.issues.append(Issue(severity, category, description, recommendation))
        logger.warning(f"[{severity}] {category}: {description}")

    def _check_exists(self, path: Path, is_dir: bool = False) -> bool:
        if is_dir:
            return path.exists() and path.is_dir()
        return path.exists() and path.is_file()

    def audit_architecture(self) -> None:
        """Validates Project Structure."""
        expected_dirs = [
            "src", "docs", "tests", "tools", 
            "tools/framework", "tools/templates", "tools/generators", 
            ".github", "docker", "scripts"
        ]
        
        passed = 0
        for d in expected_dirs:
            if self._check_exists(self.base_dir / d, is_dir=True):
                passed += 1
            else:
                self.add_issue("High", "Architecture", f"Missing directory: {d}", f"Create the {d}/ directory.")
                
        # Score calculation
        ratio = passed / len(expected_dirs)
        self.scores["Architecture"] = int(ratio * self.weights["Architecture"])

    def audit_framework(self) -> None:
        """Validates Framework SDK Components."""
        base_dir = self.base_dir / "tools" / "framework" / "base"
        expected_classes = [
            "base_generator.py", "base_writer.py", "base_directory.py", 
            "base_template.py", "base_manifest.py", "base_registry.py", "base_report.py"
        ]
        
        if not self._check_exists(base_dir, is_dir=True):
            self.add_issue("Critical", "Framework", "tools/framework/base/ not found", "Ensure DEV003 has been executed.")
            return

        passed = 0
        for f in expected_classes:
            if self._check_exists(base_dir / f):
                passed += 1
            else:
                self.add_issue("High", "Framework", f"Missing framework base: {f}", f"Implement {f} in tools/framework/base/")
                
        ratio = passed / len(expected_classes)
        self.scores["Framework"] = int(ratio * self.weights["Framework"])

    def audit_kernel(self) -> None:
        """Validates Kernel SDK Components."""
        kernel_dir = self.base_dir / "tools" / "framework" / "kernel"
        expected_modules = [
            "project.py", "workspace.py", "configuration.py", "paths.py", 
            "runtime.py", "metadata.py", "version.py", "exceptions.py", "constants.py"
        ]
        
        if not self._check_exists(kernel_dir, is_dir=True):
            self.add_issue("Critical", "Kernel", "tools/framework/kernel/ not found", "Ensure DEV006 has been executed.")
            return

        passed = 0
        for m in expected_modules:
            if self._check_exists(kernel_dir / m):
                passed += 1
            else:
                self.add_issue("High", "Kernel", f"Missing kernel module: {m}", f"Implement {m} in tools/framework/kernel/")
                
        ratio = passed / len(expected_modules)
        self.scores["Kernel"] = int(ratio * self.weights["Kernel"])

    def audit_generators(self) -> None:
        """Validates Feature Generators and Registries."""
        gen_dir = self.base_dir / "tools" / "generators"
        expected_features = ["DEV001", "DEV002", "DEV003", "DEV004", "DEV005", "DEV006"]
        
        if not self._check_exists(gen_dir, is_dir=True):
            self.add_issue("Critical", "Generators", "tools/generators/ not found", "Initialize project generators.")
            return

        # Check YAML files
        manifest_ok = self._check_exists(gen_dir / "manifest.yaml")
        registry_ok = self._check_exists(gen_dir / "registry.yaml")
        readme_ok = self._check_exists(gen_dir / "README.md")
        
        if not manifest_ok: self.add_issue("High", "Generators", "Missing manifest.yaml", "Create generator manifest.")
        if not registry_ok: self.add_issue("High", "Generators", "Missing registry.yaml", "Create generator registry.")
        if not readme_ok: self.add_issue("Medium", "Generators", "Missing README.md in generators", "Document generators.")

        # Check DEV presence dynamically
        found_devs = set()
        for py_file in gen_dir.rglob("*.py"):
            for dev in expected_features:
                if dev in py_file.name:
                    found_devs.add(dev)
                    
        for dev in expected_features:
            if dev not in found_devs:
                self.add_issue("Medium", "Generators", f"Generator {dev} not found", f"Ensure sprint {dev} is implemented.")

        passed = len(found_devs) + int(manifest_ok) + int(registry_ok) + int(readme_ok)
        total = len(expected_features) + 3
        
        ratio = passed / total
        self.scores["Generators"] = int(ratio * self.weights["Generators"])

    def audit_templates(self) -> None:
        """Validates Template Engine structure."""
        tpl_dir = self.base_dir / "tools" / "templates"
        categories = ["python", "markdown", "yaml", "json", "sql", "html"]
        
        if not self._check_exists(tpl_dir, is_dir=True):
            self.add_issue("Critical", "Templates", "tools/templates/ not found", "Ensure DEV004 has been executed.")
            return

        passed = 0
        for cat in categories:
            if self._check_exists(tpl_dir / cat, is_dir=True):
                passed += 1
            else:
                self.add_issue("High", "Templates", f"Missing template category: {cat}", f"Create tools/templates/{cat}/")

        ratio = passed / len(categories)
        self.scores["Templates"] = int(ratio * self.weights["Templates"])

    def audit_documentation(self) -> None:
        """Validates Core Documentation."""
        expected_docs = [
            (self.base_dir / "README.md", "Root README"),
            (self.base_dir / "docs" / "architecture" / "README.md", "Architecture Docs"),
            (self.base_dir / "docs" / "roadmap" / "README.md", "Roadmap"),
            (self.base_dir / "tools" / "framework" / "README.md", "Framework Docs"),
            (self.base_dir / "tools" / "framework" / "kernel" / "README.md", "Kernel Docs"),
            (self.base_dir / "tools" / "templates" / "README.md", "Template Engine Docs")
        ]
        
        passed = 0
        for path, name in expected_docs:
            if self._check_exists(path):
                passed += 1
            else:
                self.add_issue("Medium", "Documentation", f"Missing document: {name}", f"Create {path.relative_to(self.base_dir) if path.is_absolute() else path}")

        ratio = passed / len(expected_docs)
        self.scores["Documentation"] = int(ratio * self.weights["Documentation"])

    def audit_tests(self) -> None:
        """Validates Test coverage presence."""
        test_dir = self.base_dir / "tests"
        expected_subdirs = ["framework", "framework/engine", "framework/kernel", "framework/factory"]
        
        if not self._check_exists(test_dir, is_dir=True):
            self.add_issue("Critical", "Tests", "tests/ directory not found", "Initialize pytest structure.")
            return

        passed = 0
        for sub in expected_subdirs:
            if self._check_exists(test_dir / sub, is_dir=True):
                passed += 1
            else:
                self.add_issue("High", "Tests", f"Missing test module: {sub}", f"Create tests/{sub}/")

        ratio = passed / len(expected_subdirs)
        self.scores["Tests"] = int(ratio * self.weights["Tests"])

    def audit_configuration(self) -> None:
        """Validates root configuration and project health indicators."""
        expected_files = ["pyproject.toml", ".gitignore", "LICENSE", "CHANGELOG.md"]
        
        passed = 0
        for f in expected_files:
            # Tolerant check for markdown extensions on CHANGELOG
            if "CHANGELOG" in f:
                if self._check_exists(self.base_dir / "CHANGELOG.md") or self._check_exists(self.base_dir / "CHANGELOG"):
                    passed += 1
                else:
                    self.add_issue("Low", "Configuration", "Missing CHANGELOG", "Create a CHANGELOG.md file.")
            elif self._check_exists(self.base_dir / f):
                passed += 1
            else:
                self.add_issue("Medium", "Configuration", f"Missing config file: {f}", f"Add {f} to the repository root.")
                
        # Code Quality heuristic: Empty __init__.py directories check
        empty_dirs = 0
        for p in self.base_dir.rglob("*"):
            if p.is_dir() and not any(p.iterdir()) and ".git" not in p.parts:
                empty_dirs += 1
                
        if empty_dirs > 5:
            self.add_issue("Low", "Code Quality", f"Found {empty_dirs} empty directories.", "Clean up unused directories.")
            
        ratio = passed / len(expected_files)
        self.scores["Configuration"] = int(ratio * self.weights["Configuration"])

    def calculate_final_score(self) -> None:
        """Aggregates metrics and determines the verdict."""
        total = sum(self.scores.values())
        self.result.total_score = total
        
        for cat, score in self.scores.items():
            self.result.categories.append(CategoryScore(cat, score, self.weights[cat]))
            
        if total == 100:
            self.result.verdict = "READY FOR FIN101"
        elif total >= 80:
            self.result.verdict = "READY"
        elif total >= 50:
            self.result.verdict = "PARTIALLY READY"
        else:
            self.result.verdict = "NOT READY"
            
        self.result.execution_time = time.time() - self.start_time

    def generate_reports(self) -> None:
        """Outputs reports to the reports/platform/ directory."""
        report_dir = self.base_dir / "reports" / "platform"
        report_dir.mkdir(parents=True, exist_ok=True)
        
        # JSON Report
        json_path = report_dir / "platform_readiness.json"
        with open(json_path, "w", encoding="utf-8") as f:
            json.dump(asdict(self.result), f, indent=4)
            
        # Markdown Report
        md_path = report_dir / "platform_readiness.md"
        md_content = [
            f"# Platform Readiness Audit Report",
            f"**Date:** {self.result.timestamp}",
            f"**Verdict:** {self.result.verdict}",
            f"**Score:** {self.result.total_score} / 100\n",
            f"## Category Breakdown"
        ]
        for cat in self.result.categories:
            md_content.append(f"- **{cat.name}**: {cat.score} / {cat.max_score}")
            
        md_content.append("\n## Issues & Recommendations")
        if not self.result.issues:
            md_content.append("No issues found! Platform is healthy.")
        else:
            for issue in sorted(self.result.issues, key=lambda x: {"Critical": 0, "High": 1, "Medium": 2, "Low": 3}[x.severity]):
                md_content.append(f"### [{issue.severity}] {issue.category}")
                md_content.append(f"**Issue:** {issue.description}")
                md_content.append(f"**Recommendation:** {issue.recommendation}\n")
                
        with open(md_path, "w", encoding="utf-8") as f:
            f.write("\n".join(md_content))
            
        # HTML Report
        html_path = report_dir / "platform_readiness.html"
        html_content = f"""
        <html>
        <head>
            <title>Platform Readiness Report</title>
            <style>
                body {{ font-family: Arial, sans-serif; margin: 40px; color: #333; }}
                h1 {{ color: #2c3e50; }}
                .verdict {{ font-size: 24px; font-weight: bold; padding: 10px; background: #ecf0f1; border-left: 5px solid #3498db; }}
                .ready-fin101 {{ border-left-color: #2ecc71; }}
                .critical {{ color: #e74c3c; font-weight: bold; }}
                table {{ width: 100%; border-collapse: collapse; margin-top: 20px; }}
                th, td {{ padding: 12px; border: 1px solid #ddd; text-align: left; }}
                th {{ background-color: #f8f9fa; }}
            </style>
        </head>
        <body>
            <h1>Financial Intelligence Platform - Readiness Audit</h1>
            <p><strong>Timestamp:</strong> {self.result.timestamp}</p>
            <div class="verdict {'ready-fin101' if self.result.total_score >= 80 else ''}">
                Verdict: {self.result.verdict} (Score: {self.result.total_score}/100)
            </div>
            
            <h2>Category Scores</h2>
            <table>
                <tr><th>Category</th><th>Score</th><th>Max Score</th></tr>
                {"".join(f"<tr><td>{c.name}</td><td>{c.score}</td><td>{c.max_score}</td></tr>" for c in self.result.categories)}
            </table>
            
            <h2>Identified Issues</h2>
            <table>
                <tr><th>Severity</th><th>Category</th><th>Description</th><th>Recommendation</th></tr>
                {"".join(f"<tr><td class='{i.severity.lower()}'>{i.severity}</td><td>{i.category}</td><td>{i.description}</td><td>{i.recommendation}</td></tr>" for i in self.result.issues)}
            </table>
        </body>
        </html>
        """
        with open(html_path, "w", encoding="utf-8") as f:
            f.write(html_content)

    def display_dashboard(self) -> None:
        """Renders the Rich console dashboard."""
        self.console.print("\n")
        self.console.rule("[bold cyan]Platform Readiness Audit[/bold cyan]")
        
        # Scores Table
        score_table = Table(title="Category Scores", show_header=True, header_style="bold magenta")
        score_table.add_column("Category", style="cyan")
        score_table.add_column("Score", justify="right")
        score_table.add_column("Max", justify="right")
        score_table.add_column("Status", justify="center")
        
        for cat in self.result.categories:
            status = "[green]✓[/green]" if cat.score == cat.max_score else ("[yellow]![/yellow]" if cat.score > 0 else "[red]✗[/red]")
            score_table.add_row(cat.name, str(cat.score), str(cat.max_score), status)
            
        self.console.print(score_table)
        
        # Issues Table
        if self.result.issues:
            self.console.print("\n")
            issue_table = Table(title="Actionable Recommendations", show_header=True, header_style="bold red")
            issue_table.add_column("Severity")
            issue_table.add_column("Category")
            issue_table.add_column("Issue")
            issue_table.add_column("Recommendation", style="dim")
            
            # Sort by severity
            sev_order = {"Critical": 1, "High": 2, "Medium": 3, "Low": 4}
            sorted_issues = sorted(self.result.issues, key=lambda x: sev_order.get(x.severity, 5))
            
            for issue in sorted_issues:
                color = {"Critical": "bold red", "High": "red", "Medium": "yellow", "Low": "blue"}.get(issue.severity, "white")
                issue_table.add_row(
                    f"[{color}]{issue.severity}[/{color}]",
                    issue.category,
                    issue.description,
                    issue.recommendation
                )
            self.console.print(issue_table)

        # Verdict
        self.console.print("\n")
        verdict_color = "bold green" if self.result.total_score == 100 else ("bold yellow" if self.result.total_score >= 50 else "bold red")
        
        summary = Text()
        summary.append(f"Total Readiness Score: {self.result.total_score} / 100\n", style="bold")
        summary.append(f"Execution Time: {self.result.execution_time:.3f}s\n", style="dim")
        summary.append(f"\nFinal Verdict: ", style="bold")
        summary.append(f"{self.result.verdict}", style=verdict_color)
        
        self.console.print(Panel.fit(summary, title="Audit Result", border_style=verdict_color.replace("bold ", "")))

        self.console.print(f"\n[dim]Detailed reports saved to {self.base_dir / 'reports' / 'platform'}[/dim]")

    def execute(self) -> None:
        """Runs the audit sequence with progress tracking."""
        with Progress(
            SpinnerColumn(),
            TextColumn("[progress.description]{task.description}"),
            BarColumn(),
            TaskProgressColumn(),
            console=self.console
        ) as progress:
            
            task = progress.add_task("[cyan]Auditing Platform Architecture...", total=8)
            
            self.audit_architecture()
            progress.advance(task)
            
            self.audit_framework()
            progress.advance(task)
            
            self.audit_kernel()
            progress.advance(task)
            
            self.audit_generators()
            progress.advance(task)
            
            self.audit_templates()
            progress.advance(task)
            
            self.audit_documentation()
            progress.advance(task)
            
            self.audit_tests()
            progress.advance(task)
            
            self.audit_configuration()
            progress.advance(task)

        self.calculate_final_score()
        self.generate_reports()
        self.display_dashboard()


if __name__ == "__main__":
    auditor = PlatformAuditor()
    auditor.execute()
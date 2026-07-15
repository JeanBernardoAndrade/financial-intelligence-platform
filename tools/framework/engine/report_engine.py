from tools.framework.base.base_report import BaseReport
from tools.framework.models.execution_report import ExecutionReport
from rich.console import Console
from rich.table import Table

class ReportEngine(BaseReport):
    """Console reporting engine using Rich."""
    def __init__(self):
        self.console = Console()

    def display(self, report: ExecutionReport) -> None:
        """Display the generated execution metrics table."""
        table = Table(title="Generator Execution Metrics", style="cyan")
        table.add_column("Metric", style="bold")
        table.add_column("Value", justify="right")

        table.add_row("Directories created", str(report.directories_created))
        table.add_row("Files created", str(report.files_created))
        table.add_row("Files skipped", str(report.files_skipped))
        table.add_row("Execution time", f"{report.execution_time:.3f}s")

        self.console.print("\n")
        self.console.print(table)


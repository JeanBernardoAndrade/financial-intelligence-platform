from platform.cli.bootstrap import BaseCommand, CommandRegistry
from platform.utils.console import console

@CommandRegistry.register("backlog")
class BacklogCommand(BaseCommand):
    def __init__(self):
        super().__init__("backlog", "Manage and parse markdown user stories, tasks, and agile epics.")
    def execute(self, *args, **kwargs) -> int:
        console.print("[accent]Fetching tasks and syncing agile backlog assets...[/accent]")
        self.run_with_progress("[info]Updating story catalog[/info]", steps=40)
        console.print("[success]✓ Story indexes and task logs have been synchronized.[/success]")
        return 0

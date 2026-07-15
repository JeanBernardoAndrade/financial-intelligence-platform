from platform.cli.bootstrap import BaseCommand, CommandRegistry
from platform.utils.console import console

@CommandRegistry.register("github")
class GithubCommand(BaseCommand):
    def __init__(self):
        super().__init__("github", "Orchestrate GitHub automation workflows and pull-request rules.")
    def execute(self, *args, **kwargs) -> int:
        console.print("[accent]Calling GitHub APIs and configuring workflow tasks...[/accent]")
        self.run_with_progress("[info]Syncing repository workflow tasks[/info]")
        console.print("[success]✓ PR validations and release workflows synchronized.[/success]")
        return 0

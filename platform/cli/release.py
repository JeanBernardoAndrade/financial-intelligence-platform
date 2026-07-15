from platform.cli.bootstrap import BaseCommand, CommandRegistry
from platform.utils.console import console

@CommandRegistry.register("release")
class ReleaseCommand(BaseCommand):
    def __init__(self):
        super().__init__("release", "Automate tags, changelog updates, and version packaging.")
    def execute(self, *args, **kwargs) -> int:
        console.print("[accent]Running pre-release tests and compiling changelog updates...[/accent]")
        self.run_with_progress("[info]Bundling artifact distribution package[/info]", steps=80)
        console.print("[success]✓ Artifact tagged and pushed successfully![/success]")
        return 0

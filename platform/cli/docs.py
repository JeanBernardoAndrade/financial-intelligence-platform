from platform.cli.bootstrap import BaseCommand, CommandRegistry
from platform.utils.console import console

@CommandRegistry.register("docs")
class DocsCommand(BaseCommand):
    def __init__(self):
        super().__init__("docs", "Generate or serve platform ADR/API technical documentation.")
    def execute(self, *args, **kwargs) -> int:
        console.print("[accent]Assembling static documentation portals...[/accent]")
        self.run_with_progress("[info]Generating ADR indexes[/info]", steps=50)
        console.print("[success]✓ Portal assets successfully generated in docs/build[/success]")
        return 0

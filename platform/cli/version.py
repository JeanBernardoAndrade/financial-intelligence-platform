from platform.cli.bootstrap import BaseCommand, CommandRegistry
from platform.utils.console import console

@CommandRegistry.register("version")
class VersionCommand(BaseCommand):
    def __init__(self):
        super().__init__("version", "Display platform version details.")
    def execute(self, *args, **kwargs) -> int:
        console.print("[fip_banner]Financial Intelligence Platform CLI[/fip_banner]")
        console.print("[info]Version: [/info] 1.0.0-alpha.1")
        return 0

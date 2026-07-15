import sys
import click
from platform.utils.console import console
from platform.cli.bootstrap import CommandRegistry

import platform.cli.validate
import platform.cli.docs
import platform.cli.backlog
import platform.cli.github
import platform.cli.release
import platform.cli.version

BANNER = "[fip_banner]FIP CLI Engine[/fip_banner]\n"

class FipCustomHelpGroup(click.Group):
    def format_help(self, ctx, formatter):
        console.print(BANNER)
        console.print("[header]Usage:[/header]\n  fip COMMAND [ARGS]...\n")
        console.print("[header]Available commands:[/header]")
        for name in sorted(CommandRegistry._registry.keys()):
            cmd = CommandRegistry.get_command(name)
            console.print(f"  [success]{name:<12}[/success] {cmd.description}")

@click.group(cls=FipCustomHelpGroup)
def cli():
    pass

def register_click_commands():
    for cmd_name in CommandRegistry._registry.keys():
        def make_callback(name=cmd_name):
            def callback(*args, **kwargs):
                cmd_obj = CommandRegistry.get_command(name)
                sys.exit(cmd_obj.run(*args, **kwargs))
            return callback
        cli.command(name=cmd_name, help=CommandRegistry.get_command(cmd_name).description)(make_callback())

register_click_commands()

if __name__ == "__main__":
    cli()

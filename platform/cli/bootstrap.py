"""
Financial Intelligence Platform - Command Infrastructure Engine.
"""
import abc
import logging
import time
from typing import Dict, Type
from rich.progress import Progress, SpinnerColumn, TextColumn, BarColumn, TaskProgressColumn
from platform.utils.console import console

logger = logging.getLogger("fip.cli")

class BaseCommand(abc.ABC):
    def __init__(self, name: str, description: str) -> None:
        self.name = name
        self.description = description

    @abc.abstractmethod
    def execute(self, *args, **kwargs) -> int:
        pass

    def run(self, *args, **kwargs) -> int:
        logger.info(f"Starting execution of FIP command: '{self.name}'")
        start_time = time.perf_counter()
        try:
            exit_code = self.execute(*args, **kwargs)
        except Exception as e:
            logger.exception(f"Unhandled exception in command '{self.name}': {e}")
            console.print(f"\n[error]💥 Execution Error:[/error] {e}")
            exit_code = 1
        finally:
            elapsed = time.perf_counter() - start_time
            console.print(f"\n[info]⏱ Execution complete for '{self.name}' in {elapsed:.4f} seconds.[/info]")
        return exit_code

    def run_with_progress(self, task_description: str, steps: int = 100) -> None:
        with Progress(SpinnerColumn(), TextColumn("[progress.description]{task_description}"), BarColumn(), TaskProgressColumn(), console=console) as progress:
            task = progress.add_task(task_description, total=steps)
            for _ in range(steps):
                time.sleep(0.01)
                progress.update(task, advance=1)

class CommandRegistry:
    _registry: Dict[str, Type[BaseCommand]] = {}
    @classmethod
    def register(cls, name: str):
        def decorator(command_cls: Type[BaseCommand]):
            cls._registry[name] = command_cls
            return command_cls
        return decorator
    @classmethod
    def get_command(cls, name: str) -> BaseCommand:
        return cls._registry[name]()

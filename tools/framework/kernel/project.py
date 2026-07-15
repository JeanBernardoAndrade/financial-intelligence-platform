import logging
from typing import Optional
from tools.framework.kernel.constants import SDK_NAME, CURRENT_VERSION
from tools.framework.kernel.metadata import ProjectMetadata
from tools.framework.kernel.workspace import Workspace
from tools.framework.kernel.environment import Environment
from tools.framework.kernel.configuration import Configuration
from tools.framework.kernel.runtime import Runtime
from tools.framework.kernel.version import Version

logger = logging.getLogger("ProjectKernel")

class Project:
    """
    Singleton Kernel Facade.
    Acts as the single source of truth for the platform.
    """
    _instance: Optional['Project'] = None

    def __new__(cls, *args, **kwargs):
        if not cls._instance:
            cls._instance = super().__new__(cls)
            cls._instance._initialized = False
        return cls._instance

    def __init__(self):
        if self._initialized:
            return

        self.name = SDK_NAME
        self.version = Version.parse(CURRENT_VERSION)
        self.metadata = ProjectMetadata()
        self.workspace = Workspace()
        self.environment = Environment()
        self.configuration = Configuration(self.workspace.paths)
        self.runtime = Runtime()

        self._initialized = True
        logger.debug(f"Project Kernel initialized in {self.workspace.root}")

    @classmethod
    def get_instance(cls) -> 'Project':
        return cls()


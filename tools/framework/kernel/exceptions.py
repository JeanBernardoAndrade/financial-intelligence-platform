"""Kernel specific exceptions."""

class FrameworkError(Exception):
    """Base exception for the SDK Framework."""
    pass

class ProjectError(FrameworkError):
    """Raised when project invariants are violated."""
    pass

class ConfigurationError(FrameworkError):
    """Raised on configuration load/parse failures."""
    pass

class WorkspaceError(FrameworkError):
    """Raised when workspace boundaries or paths are invalid."""
    pass

class TemplateError(FrameworkError):
    """Raised when template operations fail."""
    pass


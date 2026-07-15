# Project Kernel (DEV006)

The Kernel is the central runtime component for the Financial Intelligence Platform SDK.
It encapsulates the project environment, workspace boundaries, metadata, and configuration,
exposing them as a single source of truth via the `Project` Singleton.

## Responsibilities
- **Workspace**: Automatic Path resolution (src, tools, tests).
- **Environment**: OS and Python diagnostics.
- **Configuration**: JSON/YAML/ENV cascading load.
- **Runtime**: Execution metrics.
- **Metadata**: Versioning and project info.

## Usage Example
```python
from tools.framework.kernel.project import Project

kernel = Project.get_instance()
print(kernel.workspace.paths.tools)
print(kernel.environment.python_version)
print(kernel.configuration.get('environment'))
```


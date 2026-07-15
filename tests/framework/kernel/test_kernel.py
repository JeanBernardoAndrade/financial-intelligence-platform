import pytest
from tools.framework.kernel.project import Project
from tools.framework.kernel.version import Version

def test_project_singleton():
    p1 = Project.get_instance()
    p2 = Project.get_instance()
    assert p1 is p2

def test_version_comparison():
    v1 = Version(1, 0, 0)
    v2 = Version(1, 1, 0)
    assert v1 < v2

def test_workspace_paths():
    project = Project.get_instance()
    assert project.workspace.paths.root.exists()


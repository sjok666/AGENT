"""Basic setup verification test."""

import pytest


def test_python_version() -> None:
    """Verify Python version is 3.10 or higher."""
    import sys

    assert sys.version_info >= (3, 10), "Python 3.10+ is required"


def test_imports() -> None:
    """Verify basic package imports work."""
    import src

    assert hasattr(src, "__version__")
    assert src.__version__ == "0.1.0"


def test_project_structure() -> None:
    """Verify project structure exists."""
    import os
    from pathlib import Path

    project_root = Path(__file__).parent.parent

    # Check src directories
    assert (project_root / "src").exists()
    assert (project_root / "src" / "agents").exists()
    assert (project_root / "src" / "models").exists()
    assert (project_root / "src" / "messaging").exists()
    assert (project_root / "src" / "workflow").exists()
    assert (project_root / "src" / "persistence").exists()

    # Check tests directories
    assert (project_root / "tests").exists()
    assert (project_root / "tests" / "unit").exists()
    assert (project_root / "tests" / "property").exists()
    assert (project_root / "tests" / "integration").exists()

    # Check configuration files
    assert (project_root / "pyproject.toml").exists()
    assert (project_root / "README.md").exists()

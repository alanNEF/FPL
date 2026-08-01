"""Tests for path discovery independent of working directory."""

from pathlib import Path

import pytest

from ml_fpl.exceptions import ConfigurationError
from ml_fpl.paths import ProjectPaths, find_repository_root


def test_find_repository_root_from_nested_path(repository_root: Path) -> None:
    nested = repository_root / "src" / "ml_fpl" / "data"

    assert find_repository_root(nested) == repository_root


def test_project_paths_allow_explicit_root(tmp_path: Path) -> None:
    paths = ProjectPaths.from_root(tmp_path)

    assert paths.root == tmp_path
    assert paths.raw_data == tmp_path / "data" / "raw"
    assert paths.reports == tmp_path / "reports"


def test_find_repository_root_fails_helpfully(tmp_path: Path) -> None:
    with pytest.raises(ConfigurationError, match="Could not find"):
        find_repository_root(tmp_path)

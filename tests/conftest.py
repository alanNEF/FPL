"""Shared test fixtures for repository-level behavior."""

from pathlib import Path

import pytest


@pytest.fixture
def repository_root() -> Path:
    """Return the checked-out project root."""
    return Path(__file__).resolve().parents[1]

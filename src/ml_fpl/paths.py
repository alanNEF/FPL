"""Repository path discovery independent of the caller's working directory."""

from dataclasses import dataclass
from pathlib import Path

from ml_fpl.exceptions import ConfigurationError


def find_repository_root(start: Path | None = None) -> Path:
    """Find the nearest parent containing this project's ``pyproject.toml``."""
    candidate = (start or Path(__file__)).resolve()
    if candidate.is_file():
        candidate = candidate.parent

    for directory in (candidate, *candidate.parents):
        pyproject = directory / "pyproject.toml"
        if pyproject.is_file() and 'name = "ml-fpl"' in pyproject.read_text(encoding="utf-8"):
            return directory

    raise ConfigurationError(f"Could not find the ml-fpl repository root from {candidate}")


@dataclass(frozen=True)
class ProjectPaths:
    """Standard locations, constructed from an injectable repository root."""

    root: Path
    raw_data: Path
    interim_data: Path
    processed_data: Path
    reports: Path
    configs: Path

    @classmethod
    def from_root(cls, root: Path | None = None) -> "ProjectPaths":
        """Build project paths from an explicit root or discovered root."""
        resolved_root = (root or find_repository_root()).resolve()
        return cls(
            root=resolved_root,
            raw_data=resolved_root / "data" / "raw",
            interim_data=resolved_root / "data" / "interim",
            processed_data=resolved_root / "data" / "processed",
            reports=resolved_root / "reports",
            configs=resolved_root / "configs",
        )

"""Tests for typed, cross-file YAML configuration."""

from pathlib import Path

import pytest

from ml_fpl.cli import main
from ml_fpl.config import load_project_config
from ml_fpl.exceptions import ConfigurationError


def test_load_project_config_resolves_paths(repository_root: Path) -> None:
    config = load_project_config(repository_root / "configs" / "baseline.yaml")

    assert config.paths.raw_data_dir == repository_root / "data" / "raw"
    assert config.features.rolling_windows == (3, 5, 10)
    assert config.features.target_column == "total_points"
    assert config.experiment.random_seed == 42
    assert config.experiment.validation_season == "2023-24"


def test_missing_configuration_raises_helpful_error(tmp_path: Path) -> None:
    with pytest.raises(ConfigurationError, match="does not exist"):
        load_project_config(tmp_path / "missing.yaml")


def test_missing_required_setting_identifies_key(repository_root: Path, tmp_path: Path) -> None:
    malformed = tmp_path / "baseline.yaml"
    malformed.write_text(
        f"data_config: {repository_root / 'configs' / 'data.yaml'}\n",
        encoding="utf-8",
    )

    with pytest.raises(ConfigurationError, match="features_config"):
        load_project_config(malformed)


def test_cli_validate_config_succeeds(repository_root: Path) -> None:
    exit_code = main(
        [
            "validate-config",
            "--config",
            str(repository_root / "configs" / "baseline.yaml"),
        ]
    )

    assert exit_code == 0

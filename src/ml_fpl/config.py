"""Typed YAML loading; it does not perform experiment or data-processing work."""

from dataclasses import dataclass
from pathlib import Path
from typing import Any, cast

import yaml

from ml_fpl.exceptions import ConfigurationError
from ml_fpl.paths import find_repository_root


@dataclass(frozen=True)
class DataPathsConfig:
    """Configurable data and report directories."""

    raw_data_dir: Path
    interim_data_dir: Path
    processed_data_dir: Path
    reports_dir: Path


@dataclass(frozen=True)
class FeatureConfig:
    """Feature/target boundaries needed to guard against leakage."""

    rolling_windows: tuple[int, ...]
    target_column: str
    identifier_columns: tuple[str, ...]
    forbidden_current_fixture_columns: tuple[str, ...]


@dataclass(frozen=True)
class ExperimentConfig:
    """Time-split experiment settings."""

    random_seed: int
    training_seasons: tuple[str, ...]
    validation_season: str
    test_season: str
    metrics: tuple[str, ...]


@dataclass(frozen=True)
class ProjectConfig:
    """Complete baseline configuration assembled from focused YAML files."""

    paths: DataPathsConfig
    features: FeatureConfig
    experiment: ExperimentConfig


def _load_yaml(path: Path) -> dict[str, Any]:
    if not path.is_file():
        raise ConfigurationError(f"Configuration file does not exist: {path}")
    try:
        loaded = yaml.safe_load(path.read_text(encoding="utf-8"))
    except yaml.YAMLError as error:
        raise ConfigurationError(f"Invalid YAML in {path}: {error}") from error
    if not isinstance(loaded, dict):
        raise ConfigurationError(f"Configuration root must be a mapping: {path}")
    return cast(dict[str, Any], loaded)


def _required[T](mapping: dict[str, Any], key: str, context: str, expected: type[T]) -> T:
    if key not in mapping:
        raise ConfigurationError(f"Missing required setting '{context}.{key}'")
    value = mapping[key]
    if not isinstance(value, expected):
        raise ConfigurationError(
            f"Setting '{context}.{key}' must be {expected.__name__}, got {type(value).__name__}"
        )
    return value


def _string_tuple(mapping: dict[str, Any], key: str, context: str) -> tuple[str, ...]:
    values = _required(mapping, key, context, list)
    if not all(isinstance(value, str) for value in values):
        raise ConfigurationError(f"Setting '{context}.{key}' must contain only strings")
    return tuple(values)


def _resolve_project_path(value: str, root: Path) -> Path:
    path = Path(value)
    return path if path.is_absolute() else root / path


def load_project_config(path: Path) -> ProjectConfig:
    """Load a baseline config and its referenced data and feature configs."""
    baseline_path = path.resolve()
    baseline = _load_yaml(baseline_path)
    data_reference = _required(baseline, "data_config", "root", str)
    features_reference = _required(baseline, "features_config", "root", str)
    root = find_repository_root(baseline_path)
    data_document = _load_yaml(baseline_path.parent / data_reference)
    feature_document = _load_yaml(baseline_path.parent / features_reference)

    paths_mapping = _required(data_document, "paths", "data", dict)
    features_mapping = _required(feature_document, "features", "features", dict)
    experiment_mapping = _required(baseline, "experiment", "baseline", dict)

    path_values = {
        key: _resolve_project_path(_required(paths_mapping, key, "paths", str), root)
        for key in (
            "raw_data_dir",
            "interim_data_dir",
            "processed_data_dir",
            "reports_dir",
        )
    }
    windows = _required(features_mapping, "rolling_windows", "features", list)
    if not windows or not all(isinstance(window, int) and window > 0 for window in windows):
        raise ConfigurationError(
            "Setting 'features.rolling_windows' must contain positive integers"
        )

    random_seed = _required(experiment_mapping, "random_seed", "experiment", int)
    if random_seed < 0:
        raise ConfigurationError("Setting 'experiment.random_seed' must be non-negative")

    training_seasons = _string_tuple(experiment_mapping, "training_seasons", "experiment")
    if not training_seasons:
        raise ConfigurationError("Setting 'experiment.training_seasons' cannot be empty")

    return ProjectConfig(
        paths=DataPathsConfig(**path_values),
        features=FeatureConfig(
            rolling_windows=tuple(windows),
            target_column=_required(features_mapping, "target_column", "features", str),
            identifier_columns=_string_tuple(features_mapping, "identifier_columns", "features"),
            forbidden_current_fixture_columns=_string_tuple(
                features_mapping, "forbidden_current_fixture_columns", "features"
            ),
        ),
        experiment=ExperimentConfig(
            random_seed=random_seed,
            training_seasons=training_seasons,
            validation_season=_required(experiment_mapping, "validation_season", "experiment", str),
            test_season=_required(experiment_mapping, "test_season", "experiment", str),
            metrics=_string_tuple(experiment_mapping, "metrics", "experiment"),
        ),
    )

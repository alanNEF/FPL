"""Reusable data invariants, especially temporal and target-leakage boundaries."""

from collections.abc import Collection, Sequence

import pandas as pd

from ml_fpl.exceptions import DataValidationError


def reject_forbidden_features(
    feature_columns: Collection[str],
    forbidden_current_fixture_columns: Collection[str],
    target_column: str,
) -> None:
    """Reject target or current-fixture result columns used as model inputs."""
    forbidden = set(forbidden_current_fixture_columns) | {target_column}
    leaked = sorted(set(feature_columns) & forbidden)
    if leaked:
        raise DataValidationError(
            f"Feature columns contain target/current-fixture leakage: {', '.join(leaked)}"
        )


def check_duplicate_player_fixtures(
    frame: pd.DataFrame,
    key_columns: Sequence[str] = ("season", "fixture_id", "player_id"),
) -> None:
    """Reject duplicate observations at the player-fixture prediction unit."""
    missing = [column for column in key_columns if column not in frame.columns]
    if missing:
        raise DataValidationError(f"Cannot check duplicates; missing columns: {', '.join(missing)}")
    duplicate_mask = frame.duplicated(subset=list(key_columns), keep=False)
    if duplicate_mask.any():
        count = int(duplicate_mask.sum())
        raise DataValidationError(
            f"Found {count} rows participating in duplicate player-fixture observations"
        )


def verify_ordered_boundaries(
    train_times: pd.Series,
    validation_times: pd.Series,
    test_times: pd.Series,
) -> None:
    """Require all training rows before validation, and validation before test."""
    if train_times.empty or validation_times.empty or test_times.empty:
        raise DataValidationError("Train, validation, and test partitions must be non-empty")
    train = pd.to_datetime(train_times, utc=True)
    validation = pd.to_datetime(validation_times, utc=True)
    test = pd.to_datetime(test_times, utc=True)
    if train.max() >= validation.min():
        raise DataValidationError("Training rows must all precede validation rows")
    if validation.max() >= test.min():
        raise DataValidationError("Validation rows must all precede test rows")


def check_feature_timestamps(
    frame: pd.DataFrame,
    source_timestamp_column: str = "feature_source_time",
    prediction_timestamp_column: str = "prediction_time",
) -> None:
    """Require feature source times to precede their corresponding predictions."""
    required = {source_timestamp_column, prediction_timestamp_column}
    missing = sorted(required - set(frame.columns))
    if missing:
        raise DataValidationError(
            f"Cannot check feature timestamps; missing columns: {', '.join(missing)}"
        )
    source = pd.to_datetime(frame[source_timestamp_column], utc=True)
    prediction = pd.to_datetime(frame[prediction_timestamp_column], utc=True)
    invalid = source.isna() | prediction.isna() | (source >= prediction)
    if invalid.any():
        raise DataValidationError(
            f"Found {int(invalid.sum())} rows whose feature source time is not before prediction"
        )

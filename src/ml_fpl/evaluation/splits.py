"""Chronological split utilities; random shuffling is deliberately unsupported."""

from dataclasses import dataclass

import pandas as pd

from ml_fpl.data.validate import verify_ordered_boundaries
from ml_fpl.exceptions import DataValidationError


@dataclass(frozen=True)
class DataFrameSplits:
    """Explicit train, validation, and test partitions."""

    train: pd.DataFrame
    validation: pd.DataFrame
    test: pd.DataFrame


def split_by_season(
    frame: pd.DataFrame,
    *,
    training_seasons: tuple[str, ...],
    validation_season: str,
    test_season: str,
    season_column: str = "season",
) -> DataFrameSplits:
    """Partition rows by declared season membership without shuffling."""
    if season_column not in frame.columns:
        raise DataValidationError(f"Missing season column: {season_column}")
    declared = (*training_seasons, validation_season, test_season)
    if len(set(declared)) != len(declared):
        raise DataValidationError("Train, validation, and test seasons must not overlap")

    splits = DataFrameSplits(
        train=frame.loc[frame[season_column].isin(training_seasons)].copy(),
        validation=frame.loc[frame[season_column] == validation_season].copy(),
        test=frame.loc[frame[season_column] == test_season].copy(),
    )
    if splits.train.empty or splits.validation.empty or splits.test.empty:
        raise DataValidationError("Season split produced an empty partition")
    return splits


def split_by_timestamp(
    frame: pd.DataFrame,
    *,
    validation_start: str | pd.Timestamp,
    test_start: str | pd.Timestamp,
    timestamp_column: str = "kickoff_time",
) -> DataFrameSplits:
    """Split at two UTC-normalized boundaries and verify strict chronology."""
    if timestamp_column not in frame.columns:
        raise DataValidationError(f"Missing timestamp column: {timestamp_column}")
    timestamps = pd.to_datetime(frame[timestamp_column], utc=True)
    validation_boundary = pd.Timestamp(validation_start)
    test_boundary = pd.Timestamp(test_start)
    validation_boundary = (
        validation_boundary.tz_localize("UTC")
        if validation_boundary.tzinfo is None
        else validation_boundary.tz_convert("UTC")
    )
    test_boundary = (
        test_boundary.tz_localize("UTC")
        if test_boundary.tzinfo is None
        else test_boundary.tz_convert("UTC")
    )
    if validation_boundary >= test_boundary:
        raise DataValidationError("Validation boundary must precede test boundary")

    splits = DataFrameSplits(
        train=frame.loc[timestamps < validation_boundary].copy(),
        validation=frame.loc[
            (timestamps >= validation_boundary) & (timestamps < test_boundary)
        ].copy(),
        test=frame.loc[timestamps >= test_boundary].copy(),
    )
    verify_ordered_boundaries(
        splits.train[timestamp_column],
        splits.validation[timestamp_column],
        splits.test[timestamp_column],
    )
    return splits

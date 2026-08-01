"""Tests for non-random chronological splitting."""

import pandas as pd
import pytest

from ml_fpl.evaluation.splits import split_by_season, split_by_timestamp
from ml_fpl.exceptions import DataValidationError


def test_season_split_returns_declared_partitions() -> None:
    frame = pd.DataFrame(
        {
            "season": ["2021-22", "2022-23", "2023-24", "2024-25"],
            "value": [1, 2, 3, 4],
        }
    )

    splits = split_by_season(
        frame,
        training_seasons=("2021-22", "2022-23"),
        validation_season="2023-24",
        test_season="2024-25",
    )

    assert splits.train["value"].tolist() == [1, 2]
    assert splits.validation["value"].tolist() == [3]
    assert splits.test["value"].tolist() == [4]


def test_timestamp_split_is_strictly_ordered() -> None:
    frame = pd.DataFrame(
        {"kickoff_time": pd.to_datetime(["2025-01-01", "2025-02-01", "2025-03-01"], utc=True)}
    )

    splits = split_by_timestamp(
        frame,
        validation_start="2025-02-01",
        test_start="2025-03-01",
    )

    assert splits.train["kickoff_time"].max() < splits.validation["kickoff_time"].min()
    assert splits.validation["kickoff_time"].max() < splits.test["kickoff_time"].min()


def test_overlapping_seasons_are_rejected() -> None:
    frame = pd.DataFrame({"season": ["2023-24", "2024-25"]})

    with pytest.raises(DataValidationError, match="must not overlap"):
        split_by_season(
            frame,
            training_seasons=("2023-24",),
            validation_season="2023-24",
            test_season="2024-25",
        )

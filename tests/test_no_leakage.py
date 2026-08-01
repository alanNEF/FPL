"""Tests for explicit temporal and target-leakage invariants."""

import pandas as pd
import pytest

from ml_fpl.data.validate import (
    check_duplicate_player_fixtures,
    check_feature_timestamps,
    reject_forbidden_features,
)
from ml_fpl.exceptions import DataValidationError


def test_duplicate_player_fixture_is_rejected() -> None:
    frame = pd.DataFrame(
        {
            "season": ["2024-25", "2024-25"],
            "fixture_id": [100, 100],
            "player_id": [7, 7],
        }
    )

    with pytest.raises(DataValidationError, match="duplicate player-fixture"):
        check_duplicate_player_fixtures(frame)


@pytest.mark.parametrize("leaked_column", ["total_points", "minutes", "bonus"])
def test_current_fixture_results_are_rejected(leaked_column: str) -> None:
    with pytest.raises(DataValidationError, match=leaked_column):
        reject_forbidden_features(
            ["opponent_strength", leaked_column],
            ["minutes", "bonus"],
            "total_points",
        )


def test_feature_source_must_precede_prediction() -> None:
    frame = pd.DataFrame(
        {
            "feature_source_time": ["2025-01-01T12:00:00Z", "2025-01-03T12:00:00Z"],
            "prediction_time": ["2025-01-02T12:00:00Z", "2025-01-03T12:00:00Z"],
        }
    )

    with pytest.raises(DataValidationError, match="not before prediction"):
        check_feature_timestamps(frame)

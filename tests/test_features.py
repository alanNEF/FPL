"""Tests for leakage-safe feature calculations."""

import numpy as np
import pandas as pd

from ml_fpl.features.player_features import add_shifted_rolling_mean


def test_rolling_feature_excludes_current_row() -> None:
    frame = pd.DataFrame(
        {
            "player_id": [1, 1, 1, 2, 2],
            "kickoff_time": pd.to_datetime(
                [
                    "2025-01-01",
                    "2025-01-08",
                    "2025-01-15",
                    "2025-01-01",
                    "2025-01-08",
                ],
                utc=True,
            ),
            "total_points": [2.0, 8.0, 20.0, 3.0, 9.0],
        }
    )

    result = add_shifted_rolling_mean(frame, value_column="total_points", window=2)

    expected = pd.Series([np.nan, 2.0, 5.0, np.nan, 3.0], name="total_points_rolling_2")
    pd.testing.assert_series_equal(
        result["total_points_rolling_2"].reset_index(drop=True),
        expected,
    )


def test_rolling_feature_orders_each_player_by_fixture_time() -> None:
    frame = pd.DataFrame(
        {
            "player_id": [1, 1, 1],
            "kickoff_time": pd.to_datetime(["2025-01-15", "2025-01-01", "2025-01-08"], utc=True),
            "minutes": [90.0, 30.0, 60.0],
        },
        index=[10, 20, 30],
    )

    result = add_shifted_rolling_mean(frame, value_column="minutes", window=2)

    assert result.loc[10, "minutes_rolling_2"] == 45.0
    assert pd.isna(result.loc[20, "minutes_rolling_2"])

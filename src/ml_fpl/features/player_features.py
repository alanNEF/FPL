"""Pure player feature helpers; orchestration and persistence belong elsewhere."""

import pandas as pd

from ml_fpl.exceptions import DataValidationError


def add_shifted_rolling_mean(
    frame: pd.DataFrame,
    *,
    value_column: str,
    window: int,
    player_column: str = "player_id",
    time_column: str = "kickoff_time",
) -> pd.DataFrame:
    """Add a per-player rolling mean that excludes the current fixture row."""
    if window <= 0:
        raise ValueError("window must be positive")
    required = {value_column, player_column, time_column}
    missing = sorted(required - set(frame.columns))
    if missing:
        raise DataValidationError(
            f"Cannot build rolling feature; missing columns: {', '.join(missing)}"
        )

    result = frame.copy()
    original_index = result.index
    result = result.sort_values([player_column, time_column])
    feature_name = f"{value_column}_rolling_{window}"
    result[feature_name] = result.groupby(player_column, sort=False)[value_column].transform(
        lambda values: values.shift(1).rolling(window=window, min_periods=1).mean()
    )
    return result.loc[original_index]

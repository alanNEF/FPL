"""Honest baseline predictors used to establish a minimum modeling standard."""

from dataclasses import dataclass, field

import pandas as pd

from ml_fpl.exceptions import DataValidationError


@dataclass
class PositionMeanPredictor:
    """Predict the training-set target mean for each position."""

    position_column: str = "position"
    target_column: str = "total_points"
    _means: pd.Series = field(init=False, repr=False)
    _global_mean: float = field(init=False, repr=False)

    def fit(self, frame: pd.DataFrame) -> "PositionMeanPredictor":
        """Learn position and global means from training rows only."""
        missing = {self.position_column, self.target_column} - set(frame.columns)
        if missing:
            raise DataValidationError(f"Missing baseline columns: {', '.join(sorted(missing))}")
        self._means = frame.groupby(self.position_column)[self.target_column].mean()
        self._global_mean = float(frame[self.target_column].mean())
        return self

    def predict(self, frame: pd.DataFrame) -> pd.Series:
        """Predict from fitted means, falling back for unseen positions."""
        if not hasattr(self, "_means"):
            raise DataValidationError("PositionMeanPredictor must be fitted before prediction")
        if self.position_column not in frame.columns:
            raise DataValidationError(f"Missing prediction column: {self.position_column}")
        predictions = frame[self.position_column].map(self._means).fillna(self._global_mean)
        return predictions.astype(float).rename("prediction")

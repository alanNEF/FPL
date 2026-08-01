# Modeling principles

- Start with simple position means and shifted recent averages.
- Compare the first learned models against those baselines.
- Favor gradient-boosted trees as the first tabular model.
- Treat neural networks as experiments, not presumed improvements.
- Measure point accuracy and player ranking using MAE, RMSE, Gameweek-level Spearman
  correlation, and top-k decision metrics.
- Separate unconstrained player prediction from constrained team optimization.
- Keep expected-minutes uncertainty visible; consider a separate minutes component only
  after the data supports it.
- Prefer calibrated, reproducible estimates to needless complexity.
- Use chronological or walk-forward evaluation and reserve the final test season.
- Record features, data range, hyperparameters, metrics, seed, and code version.


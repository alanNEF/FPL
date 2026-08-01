# Phase 1 plan: player-performance baseline

## Work

1. Select and retrieve a reproducible historical FPL player-fixture source.
2. Audit season schemas, coverage, duplicates, nulls, timestamps, and known rule changes.
3. Normalize player and team identities without assuming season-scoped IDs are global.
4. Build shifted rolling features that exclude the predicted fixture.
5. Create chronological train, validation, and untouched test partitions.
6. Implement position-mean and recent-average baselines.
7. Train a first gradient-boosted tabular model.
8. Evaluate point accuracy and ranking by position and Gameweek.
9. Produce a versioned projected-points table at player-fixture and Gameweek levels.
10. Write an error-analysis report and register the experiment.

## Completion criteria

- The source, license/terms, retrieval, raw immutability, and schema audit are documented.
- Processed data conforms to the player-fixture contract, including Blank/Double Gameweeks.
- Automated tests demonstrate shifted features, chronological splits, distinct targets, and
  feature-source timestamps preceding predictions.
- Baselines and the learned model run reproducibly from code/configuration, not a notebook.
- Validation and untouched test metrics include MAE, RMSE, Gameweek Spearman, and at least
  one top-k metric, broken down by position.
- Predictions, experiment metadata, and error analysis are saved under documented,
  non-sensitive report paths.


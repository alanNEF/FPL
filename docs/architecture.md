# Architecture

The intended flow is:

```text
Raw historical data and API snapshots
        ↓
Validation and identity normalization
        ↓
Leakage-safe feature construction
        ↓
Processed player-fixture dataset
        ↓
Chronological training and backtesting
        ↓
Per-player expected-point predictions
        ↓
Future lineup and transfer optimization
```

Only the foundation and reusable safeguards are implemented today.

## Package responsibilities

- `ml_fpl.config` and `ml_fpl.paths` load explicit settings and locate standard directories.
- `ml_fpl.data` owns ingestion boundaries, lightweight schemas, identity concepts, and data
  invariants. Raw snapshots must be immutable.
- `ml_fpl.features` owns pure leakage-safe transformations. It does not choose splits or
  train models.
- `ml_fpl.models` owns baseline and future fitted predictors. Optimization will remain
  separate.
- `ml_fpl.evaluation` owns chronological splits, future backtests, metrics, and plots.
- `ml_fpl.cli` exposes thin operational commands and delegates domain work.

Dataframes are the initial in-memory boundary and Parquet is preferred for processed
tables. External clients and paths should be passed explicitly. Stored timestamps use UTC;
prediction-time features must come from strictly earlier source timestamps.

See the [data contract](data-contract.md), [modeling principles](modeling-principles.md),
and [initial structure ADR](decisions/0001-initial-project-structure.md).


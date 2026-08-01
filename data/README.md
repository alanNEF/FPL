# Data directories

- `raw/historical/`: immutable source files partitioned by source/season.
- `raw/api_snapshots/`: immutable timestamped responses.
- `interim/`: reproducible intermediate outputs.
- `processed/`: leakage-safe modeling tables, preferably Parquet.

Data contents are ignored by Git; only directory markers are committed. Never overwrite raw
inputs, store credentials, or treat a present-day API value as historical state.


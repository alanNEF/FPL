# ML FPL

ML FPL is a Python foundation for leakage-safe Fantasy Premier League player
predictions and, later, constrained team decisions. It is currently at **Phase 0:
project foundation**. It does not yet provide reliable lineup, captain, or transfer advice.

Official FPL rules and API behavior can change. Verify them against authoritative sources
before encoding decisions or relying on an endpoint.

## Architecture

Historical data and timestamped API snapshots flow through validation and identity
normalization, leakage-safe feature construction, chronological training/backtesting, and
per-player expected-point prediction. Lineup and transfer optimization is deliberately
downstream of prediction. See [the architecture](docs/architecture.md).

## Repository map

- `src/ml_fpl/`: executable package and source of truth for behavior.
- `configs/`: data, feature, and experiment settings.
- `tests/`: behavioral contracts and leakage invariants.
- `docs/`: durable knowledge, architecture, plans, and decisions.
- `data/`: ignored raw, interim, and processed data locations.
- `notebooks/`: non-authoritative exploration.
- `reports/`: experiment registry and generated figures.
- `scripts/`: repository-level validation utilities.

## Setup

Python 3.12 or newer is required.

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -e ".[dev]"
```

With `uv`, `uv sync --extra dev` is also suitable.

## Common commands

```bash
python -m ml_fpl info
python -m ml_fpl validate-config --config configs/baseline.yaml
make format
make check
```

## Documentation

Start with the [documentation index](docs/README.md), then read the
[project overview](docs/project-overview.md), [architecture](docs/architecture.md), and
[Phase 1 plan](docs/plans/phase-1-plan.md). Record new domain and source knowledge under
`docs/knowledge-base/`, unresolved questions in `open-questions.md`, decisions as ADRs,
and experiment outcomes in `reports/experiment-results.csv`.


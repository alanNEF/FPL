# Agent guide

## Project mission

ML FPL will eventually predict player FPL performance, evaluate lineups, recommend
transfers, predict price changes, and optimize squads, lineups, captaincy, and transfers
under official constraints. Player-level expected-points prediction is the first modeling
foundation. The repository is currently a Phase 0 scaffold, not a decision engine.

## Required reading order

Before changing code, read:

1. `AGENTS.md`
2. `docs/README.md`
3. `docs/project-overview.md`
4. `docs/architecture.md`
5. The relevant file in `docs/plans/`
6. Relevant records in `docs/decisions/`
7. Tests near the area being changed

## Sources of truth

- `src/`: executable behavior.
- `docs/`: project knowledge, current architecture, plans, and decisions.
- `configs/`: configurable runtime and experiment settings.
- `tests/`: expected behavior and invariants.
- `notebooks/`: exploration only; migrate useful logic into `src/`.
- `reports/experiment-results.csv`: initial experiment registry.

Generated data and trained models are not committed unless explicitly approved.

## Working rules

- Inspect existing code before editing and extend existing abstractions when appropriate.
- Keep changes narrow; do not introduce unrequested large refactors.
- Add or update tests when behavior changes, and update relevant documentation with it.
- Keep planned behavior separate from implemented behavior.
- Record consequential technical choices in `docs/decisions/`.
- Put unresolved questions in `docs/knowledge-base/open-questions.md`.
- Do not silently change public interfaces or introduce undocumented dependencies.
- Never commit credentials, tokens, sensitive API responses, large datasets, or model artifacts.
- Never claim a command passed unless it was run. Report commands that could not run.
- Do not add fake placeholder implementations that appear complete. Use an explicit
  `NotImplementedError` or explanatory module documentation.

## ML and data safety

- Never randomly split time-ordered FPL observations. Use chronological or walk-forward
  validation.
- Exclude current-fixture and future-fixture information from features.
- Shift rolling player features so the predicted fixture is excluded.
- Track event time, capture time, prediction time, and Gameweek deadline when available.
- Store timestamps in UTC and serialize them as ISO 8601.
- Preserve raw, timestamped snapshots; never overwrite them.
- Treat official FPL IDs as season-specific unless verified otherwise. Prefer player code or
  another audited stable identifier across seasons.
- Keep target columns separate from feature columns and test leakage invariants.
- Record data range, features, hyperparameters, metrics, random seed, and code version for
  every experiment.
- Do not repeatedly tune against the final test season.

## Coding standards

- Use Python 3.12+, type hints, focused functions, and descriptive names.
- Use `pathlib.Path`, standard structured logging, and reproducible random seeds.
- Raise helpful domain exceptions. Do not use bare `except`.
- Do not suppress lint or type errors without an explanation.
- Avoid global mutable state and hidden behavior. Inject paths and external clients.
- Prefer pure feature functions and typed dataclasses when they clarify interfaces.
- Keep executable implementations out of notebooks.
- Module docstrings should state responsibility and, where useful, what is out of scope.
- Comments should explain invariants, leakage risks, or non-obvious decisions.

## Validation

Run the relevant subset, and normally all of these before handoff:

```bash
ruff format --check .
ruff check .
mypy src
pytest
python scripts/check_project.py
```

`make check` is equivalent. Fix failures caused by your change.

## Documentation update map

| Change | Documentation |
|---|---|
| Architecture changed | `docs/architecture.md` |
| Major technical decision | New ADR in `docs/decisions/` |
| Phase plan changed | Relevant file in `docs/plans/` |
| New FPL domain insight | `docs/knowledge-base/fpl-domain-notes.md` |
| New data source | `docs/knowledge-base/data-sources.md` |
| New unresolved issue | `docs/knowledge-base/open-questions.md` |
| Data contract changed | `docs/data-contract.md` |
| Model assumptions changed | `docs/modeling-principles.md` |

## graphify

This project has a knowledge graph at graphify-out/ with god nodes, community structure, and cross-file relationships.

When the user types `/graphify`, use the installed graphify skill or instructions before doing anything else.

Rules:
- For codebase questions, first run `graphify query "<question>"` when graphify-out/graph.json exists. Use `graphify path "<A>" "<B>"` for relationships and `graphify explain "<concept>"` for focused concepts. These return a scoped subgraph, usually much smaller than GRAPH_REPORT.md or raw grep output.
- Dirty graphify-out/ files are expected after hooks or incremental updates; dirty graph files are not a reason to skip graphify. Only skip graphify if the task is about stale or incorrect graph output, or the user explicitly says not to use it.
- If graphify-out/wiki/index.md exists, use it for broad navigation instead of raw source browsing.
- Read graphify-out/GRAPH_REPORT.md only for broad architecture review or when query/path/explain do not surface enough context.
- After modifying code, run `graphify update .` to keep the graph current (AST-only, no API cost).

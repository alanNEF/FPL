# ADR 0001: Initial project structure

## Status

Accepted

## Context

The project needs a navigable foundation for iterative human/agent development while
protecting future time-ordered modeling from leakage and undocumented notebook logic.

## Decision

Use Python 3.12 with a `src/` package layout. Keep durable knowledge in a documentation-first
knowledge base, human-editable settings in YAML, and processed tabular data in Parquet.
Express chronological splitting and leakage boundaries as tested code. Restrict notebooks
to non-authoritative exploration.

## Consequences

Imports behave consistently after installation, responsibilities are explicit, and agents
have a required reading path. Configuration requires validation, processed artifacts need
Parquet tooling, and exploratory findings must be promoted into code/docs before reliance.

## Alternatives considered

- A flat package layout was simpler initially but more prone to accidental local imports.
- Python configuration offered stronger expressiveness but unnecessary executable behavior.
- CSV was more universal but weaker for typed, larger processed tables.
- Notebook-led development was faster for experiments but obscured reusable behavior and
  temporal invariants.


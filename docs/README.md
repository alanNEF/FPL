# Documentation index

This directory is the durable knowledge base. Documents describing current behavior must
not claim planned work is implemented.

## Authoritative documents

- [Project overview](project-overview.md): mission, scope, and current stage.
- [Architecture](architecture.md): current package boundaries and intended data flow.
- [Data contract](data-contract.md): intended prediction unit and temporal invariants.
- [Modeling principles](modeling-principles.md): durable evaluation and modeling rules.
- [Glossary](glossary.md): canonical project terms.
- [Roadmap](roadmap.md): future phases, not current behavior.

Executable behavior remains authoritative in `src/`, settings in `configs/`, and tested
invariants in `tests/`.

## Knowledge, plans, and decisions

- [Knowledge base](knowledge-base/README.md) holds domain notes, candidate data sources,
  and unresolved questions. Put uncertainty in
  [open questions](knowledge-base/open-questions.md), not in current-behavior docs.
- [Plans](plans/README.md) describe proposed work and completion criteria. Plans are not
  proof of implementation. The active next plan is
  [Phase 1](plans/phase-1-plan.md).
- [Decision records](decisions/README.md) explain significant technical choices and their
  consequences. The foundation is recorded in
  [ADR 0001](decisions/0001-initial-project-structure.md).
- Experiment outputs belong in `reports/`, initially in `experiment-results.csv`.

When behavior changes, update the code, nearby tests, and any affected architecture, data
contract, modeling principle, plan, ADR, or domain note in the same change. The root
`AGENTS.md` contains the update map.

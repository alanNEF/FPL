# Candidate data sources

No source is selected yet. Phase 1 must evaluate licensing, schema stability, timestamp
semantics, completeness, and reproducibility.

- **Official FPL endpoints:** candidate for current bootstrap, fixture, event, and player
  information. Publicly reachable endpoints must not be described as a guaranteed,
  formally supported API without evidence.
- **Historical community datasets:** potentially useful for past player-fixture results;
  audit season coverage, transformations, identifiers, and missing rows.
- **Understat or comparable expected-stat sources:** possible enrichment, subject to usage
  terms, identity matching, and historical availability before prediction time.
- **Fixture and team-strength data:** investigate official and reproducible sources, with
  publication timestamps when strengths can be revised.
- **Price and transfer snapshots:** require repeated pre-deadline capture; present-day
  values cannot reconstruct historical information states.

For every chosen source, document its owner, URL, terms, retrieval method, raw storage
format, capture policy, and known schema changes.


# Intended data contract

This contract guides Phase 1; it does not claim a completed pipeline.

- Prediction unit: one player-fixture.
- Prediction moment: before the relevant FPL Gameweek deadline.
- Initial target: fixture-level FPL `total_points`.
- Initial horizon: the player's next fixture.
- Gameweek projection: the sum of fixture predictions, including multiple fixtures.
- Blank Gameweeks contain no player-fixture prediction for the blank team; Double Gameweeks
  contain distinct fixture rows that may be summed.
- Every historical feature must use only information available before its predicted fixture
  and prediction time.
- Raw ingested data is immutable and stored as timestamped snapshots.

Core identity fields are season, gameweek, fixture ID, player ID/code, team, and opponent.
Core temporal fields are kickoff time, capture time, prediction time, and deadline when
available. Current-fixture results and the target must never enter the model feature set.
See [modeling principles](modeling-principles.md).


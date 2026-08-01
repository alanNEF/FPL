# Project overview

## Mission

ML FPL aims to support four product capabilities:

1. Predict individual player FPL performance.
2. Evaluate a squad or starting lineup.
3. Recommend transfers and optimize squads, lineups, and captaincy under constraints.
4. Predict player price changes.

Player-fixture expected points are the foundation: lineup and transfer choices require a
comparable estimate of each player's future contribution before constraints and preferences
can be optimized.

## Current stage

Phase 0 establishes package boundaries, configuration, temporal safeguards, baseline
interfaces, tests, and project knowledge. The small implemented surface validates
configuration, discovers project paths, checks key leakage/data invariants, creates
chronological splits, and supports honest baseline feature/prediction helpers.

## Out of scope

This scaffold does not download data, claim stable API behavior, train production models,
run neural networks, predict prices, or recommend teams/transfers. Those capabilities
require audited data and explicit later phases.


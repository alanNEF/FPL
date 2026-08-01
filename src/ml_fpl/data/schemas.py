"""Lightweight table contracts; full dataframe validation is intentionally deferred."""

from dataclasses import dataclass


@dataclass(frozen=True)
class TableSchema:
    """A named set of required columns with explicit target/result fields."""

    name: str
    required_columns: frozenset[str]
    current_fixture_result_columns: frozenset[str] = frozenset()


IDENTITY_COLUMNS = frozenset({"season", "gameweek", "fixture_id", "player_id"})
TEMPORAL_COLUMNS = frozenset({"kickoff_time", "captured_at"})

PLAYER_SNAPSHOT_SCHEMA = TableSchema(
    name="player_snapshot",
    required_columns=frozenset(
        {"season", "gameweek", "player_id", "player_code", "team_id", "captured_at"}
    ),
)

FIXTURE_SNAPSHOT_SCHEMA = TableSchema(
    name="fixture_snapshot",
    required_columns=frozenset(
        {
            "season",
            "gameweek",
            "fixture_id",
            "team_id",
            "opponent_id",
            "kickoff_time",
            "captured_at",
        }
    ),
)

PLAYER_FIXTURE_HISTORY_SCHEMA = TableSchema(
    name="player_fixture_history",
    required_columns=frozenset(
        {
            "season",
            "gameweek",
            "fixture_id",
            "player_id",
            "player_code",
            "team_id",
            "opponent_id",
            "kickoff_time",
            "captured_at",
            "was_home",
            "minutes",
            "total_points",
        }
    ),
    current_fixture_result_columns=frozenset(
        {
            "minutes",
            "total_points",
            "goals_scored",
            "assists",
            "clean_sheets",
            "goals_conceded",
            "bonus",
            "bps",
        }
    ),
)

TEAM_SNAPSHOT_SCHEMA = TableSchema(
    name="team_snapshot",
    required_columns=frozenset({"season", "gameweek", "team_id", "captured_at"}),
)

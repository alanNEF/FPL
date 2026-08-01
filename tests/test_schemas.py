"""Tests for lightweight schema boundaries."""

from ml_fpl.data.schemas import PLAYER_FIXTURE_HISTORY_SCHEMA


def test_player_fixture_schema_distinguishes_results_from_identity() -> None:
    schema = PLAYER_FIXTURE_HISTORY_SCHEMA

    assert {"season", "fixture_id", "player_id", "kickoff_time"} <= schema.required_columns
    assert {"minutes", "total_points"} <= schema.current_fixture_result_columns
    assert "player_code" not in schema.current_fixture_result_columns

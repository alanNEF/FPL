"""Cross-season identity boundary; official IDs must not be assumed globally stable."""

from dataclasses import dataclass


@dataclass(frozen=True)
class PlayerIdentity:
    """Season-scoped identifiers plus a preferred stable player code."""

    season: str
    player_id: int
    player_code: int | None

"""Current-snapshot ingestion boundary; it must preserve timestamped raw responses."""


def collect_current_snapshot() -> None:
    """Signal that live API collection is outside the Phase 0 scaffold."""
    raise NotImplementedError(
        "Current snapshot collection is intentionally deferred to a documented ingestion task."
    )

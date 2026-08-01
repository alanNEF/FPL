"""Historical ingestion boundary; source selection is a Phase 1 decision."""


def download_historical_data() -> None:
    """Signal that no historical source has been selected in the scaffold."""
    raise NotImplementedError(
        "Historical download is intentionally deferred until a source is selected and documented."
    )

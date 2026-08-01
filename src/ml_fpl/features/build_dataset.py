"""Processed dataset orchestration boundary; feature helpers remain independently testable."""


def build_dataset() -> None:
    """Signal that dataset assembly begins only after Phase 1 ingestion."""
    raise NotImplementedError(
        "Dataset assembly requires an audited historical source and is not part of Phase 0."
    )

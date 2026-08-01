"""Prediction orchestration boundary; model-specific prediction remains explicit."""


def generate_predictions() -> None:
    """Signal that persisted model prediction is not part of Phase 0."""
    raise NotImplementedError("Prediction generation requires a trained, evaluated model artifact.")

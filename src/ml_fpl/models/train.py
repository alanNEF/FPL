"""Model-training boundary; production training is intentionally not implemented."""


def train_model() -> None:
    """Signal that model training is beyond the initial scaffold."""
    raise NotImplementedError(
        "Model training starts after Phase 1 data and baselines are validated."
    )

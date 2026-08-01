"""Central logging setup; modules should not mutate global logging at import time."""

import logging


def configure_logging(level: int = logging.INFO) -> None:
    """Configure a concise application log format for CLI use."""
    logging.basicConfig(level=level, format="%(levelname)s %(name)s: %(message)s")

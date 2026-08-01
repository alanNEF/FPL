"""Small operational CLI; model workflows remain in their domain modules."""

import argparse
import logging
import platform
from collections.abc import Sequence
from pathlib import Path

from ml_fpl.config import load_project_config
from ml_fpl.constants import PACKAGE_NAME, SCAFFOLD_STAGE
from ml_fpl.exceptions import MLFplError
from ml_fpl.logging_config import configure_logging
from ml_fpl.paths import find_repository_root

LOGGER = logging.getLogger(__name__)


def build_parser() -> argparse.ArgumentParser:
    """Create the CLI parser without executing commands."""
    parser = argparse.ArgumentParser(prog=PACKAGE_NAME)
    subparsers = parser.add_subparsers(dest="command", required=True)
    subparsers.add_parser("info", help="Show scaffold and environment information")
    validate = subparsers.add_parser("validate-config", help="Load and validate configuration")
    validate.add_argument("--config", type=Path, required=True)
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    """Run one CLI command and return a process exit code."""
    configure_logging()
    args = build_parser().parse_args(argv)
    try:
        if args.command == "info":
            LOGGER.info("Package: %s", PACKAGE_NAME)
            LOGGER.info("Project root: %s", find_repository_root())
            LOGGER.info("Python: %s", platform.python_version())
            LOGGER.info("Stage: %s", SCAFFOLD_STAGE)
        elif args.command == "validate-config":
            config = load_project_config(args.config)
            LOGGER.info(
                "Valid configuration: target=%s, validation=%s, test=%s",
                config.features.target_column,
                config.experiment.validation_season,
                config.experiment.test_season,
            )
    except MLFplError as error:
        LOGGER.error("%s", error)
        return 2
    return 0

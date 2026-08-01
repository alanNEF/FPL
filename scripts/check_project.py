#!/usr/bin/env python3
"""Validate repository structure, configuration, package import, and doc navigation."""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from ml_fpl import __version__  # noqa: E402
from ml_fpl.config import load_project_config  # noqa: E402
from ml_fpl.exceptions import ConfigurationError  # noqa: E402

REQUIRED_FILES = (
    "AGENTS.md",
    "README.md",
    "pyproject.toml",
    ".gitignore",
    ".python-version",
    "Makefile",
    "configs/data.yaml",
    "configs/features.yaml",
    "configs/baseline.yaml",
    "docs/README.md",
    "docs/project-overview.md",
    "docs/architecture.md",
    "docs/roadmap.md",
    "docs/glossary.md",
    "docs/data-contract.md",
    "docs/modeling-principles.md",
    "docs/plans/phase-1-plan.md",
    "docs/decisions/0001-initial-project-structure.md",
    "src/ml_fpl/__init__.py",
)
REQUIRED_DIRECTORIES = (
    "data/raw/historical",
    "data/raw/api_snapshots",
    "data/interim",
    "data/processed",
    "docs/knowledge-base",
    "docs/plans",
    "docs/decisions",
    "notebooks",
    "reports/figures",
    "scripts",
    "tests",
)
REQUIRED_DOC_LINKS = (
    "project-overview.md",
    "architecture.md",
    "roadmap.md",
    "data-contract.md",
    "modeling-principles.md",
    "plans/phase-1-plan.md",
    "decisions/0001-initial-project-structure.md",
    "knowledge-base/open-questions.md",
)


def collect_failures() -> list[str]:
    """Return all structural failures instead of stopping at the first."""
    failures = [
        f"Missing required file: {relative}"
        for relative in REQUIRED_FILES
        if not (ROOT / relative).is_file()
    ]
    failures.extend(
        f"Missing required directory: {relative}"
        for relative in REQUIRED_DIRECTORIES
        if not (ROOT / relative).is_dir()
    )

    docs_index_path = ROOT / "docs" / "README.md"
    if docs_index_path.is_file():
        docs_index = docs_index_path.read_text(encoding="utf-8")
        failures.extend(
            f"docs/README.md does not link to: {link}"
            for link in REQUIRED_DOC_LINKS
            if link not in docs_index
        )

    try:
        load_project_config(ROOT / "configs" / "baseline.yaml")
    except ConfigurationError as error:
        failures.append(f"Configuration validation failed: {error}")

    if not __version__:
        failures.append("Package imported but __version__ is empty")
    return failures


def main() -> int:
    """Print a compact report and return nonzero when any check fails."""
    failures = collect_failures()
    if failures:
        for failure in failures:
            print(f"FAIL: {failure}")
        return 1
    print("Project structure, documentation links, configuration, and import are valid.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

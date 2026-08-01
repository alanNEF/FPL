.PHONY: install format lint typecheck test structure check info

install:
	python -m pip install -e ".[dev]"

format:
	ruff format .

lint:
	ruff format --check .
	ruff check .

typecheck:
	mypy src

test:
	pytest

structure:
	python scripts/check_project.py

check: lint typecheck test structure

info:
	python -m ml_fpl info


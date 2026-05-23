.PHONY: help scaffold-pattern create format format-check lint type-check test test-python test-rust build build-python build-rust check clean

PYTHON ?= python
CATEGORY ?=
PATTERN ?=
LANGUAGES ?= python,rust
FORCE ?= 0

.DEFAULT_GOAL := help

help:
	@echo "Design Patterns - local workflow"
	@echo "  make scaffold-pattern CATEGORY=<behavioral|creational|structural> PATTERN=<snake_case> [LANGUAGES=python,rust] [FORCE=1]"
	@echo "  make create CATEGORY=<...> PATTERN=<...> [LANGUAGES=python,rust] [FORCE=1]"
	@echo "  make format           - Format Python files"
	@echo "  make format-check     - Check Python formatting"
	@echo "  make lint             - Run Ruff lint"
	@echo "  make type-check       - Run Pyright"
	@echo "  make test             - Run Python and Rust tests"
	@echo "  make build            - Build Python package and Rust crates"
	@echo "  make check            - format-check + lint + type-check + test"
	@echo "  make clean            - Remove build/cache artifacts"

create: scaffold-pattern

scaffold-pattern:
	@if [ -z "$(CATEGORY)" ] || [ -z "$(PATTERN)" ]; then \
		echo "CATEGORY and PATTERN are required"; \
		exit 1; \
	fi
	@cmd="$(PYTHON) scripts/scaffold_pattern.py --category $(CATEGORY) --pattern $(PATTERN) --languages $(LANGUAGES)"; \
	if [ "$(FORCE)" = "1" ]; then cmd="$$cmd --force"; fi; \
	echo "$$cmd"; \
	$$cmd

format:
	@uv run ruff format .

format-check:
	@uv run ruff format --check .

lint:
	@uv run ruff check .

type-check:
	@uv run pyright .

test: test-python test-rust

test-python:
	@uv run pytest -q

test-rust:
	@set -e; \
	crates=$$(find behavioral creational structural -type f -name Cargo.toml | sort); \
	if [ -z "$$crates" ]; then \
		echo "No Rust crates found."; \
		exit 0; \
	fi; \
	for crate in $$crates; do \
		dir=$$(dirname "$$crate"); \
		echo "cargo test --manifest-path $$crate"; \
		cargo test --manifest-path "$$crate"; \
	done

build: build-python build-rust

build-python:
	@uv run python -m build

build-rust:
	@set -e; \
	crates=$$(find behavioral creational structural -type f -name Cargo.toml | sort); \
	if [ -z "$$crates" ]; then \
		echo "No Rust crates found."; \
		exit 0; \
	fi; \
	for crate in $$crates; do \
		echo "cargo build --manifest-path $$crate"; \
		cargo build --manifest-path "$$crate"; \
	done

check: format-check lint type-check test

clean:
	@find . -type d -name __pycache__ -prune -exec rm -rf {} +
	@find . -type d -name .pytest_cache -prune -exec rm -rf {} +
	@find . -type d -name .ruff_cache -prune -exec rm -rf {} +
	@find . -type d -name .pyright -prune -exec rm -rf {} +
	@find . -type d -name target -prune -exec rm -rf {} +
	@find . -type d -name dist -prune -exec rm -rf {} +
	@find . -type d -name htmlcov -prune -exec rm -rf {} +
	@rm -f .coverage

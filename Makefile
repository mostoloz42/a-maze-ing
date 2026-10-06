PYTHON = python3
NAME = a_maze_ing.py
PIP = pip
CONFIG = config.txt
VENV = .venv

VENV_PYTHON = $(VENV)/bin/python

# Default goal
.DEFAULT_GOAL := help

install: ##  Install project dependencies
	$(PYTHON) -m venv $(VENV)
	$(VENV_PYTHON) -m pip install -r requirements.txt
	@echo "Virtual environment ready."
	@echo "Activate it manually with: source $(VENV)/bin/activate"

run: ##  Execute the main script of your project
	$(VENV_PYTHON) $(NAME) $(CONFIG)

debug: ##  Run the main script in debug mode using Python’s built-in debugger
	$(VENV_PYTHON) -m pdb $(NAME) $(CONFIG)

clean: ## Remove build artifacts and virtual environment
	@echo "Cleaning caches..."
	@find . -type d \( -name '__pycache__' -o -name '.mypy_cache' -o -name '.pytest_cache' \) -prune -exec rm -rf {} +
	@echo "Removing generated .txt files..."
	@find . -type f -name '*.txt' ! -name 'config.txt' ! -name 'requirements.txt' -delete
	@echo "Removing venv..."
	@rm -rf $(VENV)

lint: ## Check code style with flake8 and mypy
	@echo "Checking standard coding..."
	@-flake8 .
	@echo "\nChecking  static type checking..."
	@-mypy . --warn-return-any --warn-unused-ignores --ignore-missing-imports --disallow-untyped-defs --check-untyped-defs

lint-strict: ## Check code style with flake8 and mypy --strict
	@echo "Checking standard coding..."
	@-flake8 .
	@echo "\nChecking  static type checking strictingly..."
	@-mypy . --strict

test: ## Run tests
	$(PYTHON) -m pytest tests -s

package:  ## Build package
	$(PIP) install build --quiet
	$(PYTHON) -m build
	@echo "Package built in dist/"
	@echo "Package usage:"
	@echo "'pip install dist/mazegen-1.0.0.tar.gz' or 'pip install dist/mazegen-1.0.0-py3-none-any.whl'"

.PHONY: install run debug clean lint lint-strict package test

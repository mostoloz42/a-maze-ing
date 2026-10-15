PYTHON = python3
MAIN = a_maze_ing.py
CONFIG = config.txt
PACKAGE_DIR = mazegen
VENV = venv

VENV_PYTHON = $(VENV)/bin/python

install:
	$(PYTHON) -m venv $(VENV)
	$(VENV_PYTHON) -m pip install build flake8 mypy
	@echo "Virtual environment ready."
	@echo "You could activate it manually with: source $(VENV)/bin/activate"
	$(VENV_PYTHON) -m build
	@echo "Package built in dist/"
	@echo "Package usage:"
	@echo "'pip install dist/mazegen-1.0.0.tar.gz' or 'pip install dist/mazegen-1.0.0-py3-none-any.whl'"
run:
	$(VENV_PYTHON) $(MAIN) $(CONFIG)

debug:
	$(VENV_PYTHON) -m pdb $(MAIN) $(CONFIG)

clean:
	rm -rf __pycache__ $(PACKAGE_DIR)/__pycache__ .mypy_cache ${PACKAGE_DIR}/.mypy_cache dist build *.egg-info $(VENV)

lint:
	$(VENV_PYTHON) -m flake8 $(MAIN) $(PACKAGE_DIR)
	$(VENV_PYTHON) -m mypy --warn-return-any --warn-unused-ignores --ignore-missing-imports --disallow-untyped-defs --check-untyped-defs $(MAIN) $(PACKAGE_DIR)

lint-strict:
	$(VENV_PYTHON) -m flake8 $(MAIN) $(PACKAGE_DIR)
	$(VENV_PYTHON) -m mypy --strict $(MAIN) $(PACKAGE_DIR)

.PHONY: install run debug clean lint lint-strict

PORT=5000
VENV=venv
PYTHON=$(VENV)/bin/python
PIP=$(VENV)/bin/pip

.PHONY: help venv install analyze validate report detect-poison test clean

help:
	@echo "CacheOptimizer Subcommands:"
	@echo "  venv            Create virtual environment"
	@echo "  install         Install dependencies"
	@echo "  analyze         Analyze build scans in artifacts/"
	@echo "  validate        Validate local environment hermeticity"
	@echo "  report          Generate detailed CI health report"
	@echo "  detect-poison   Detect cache poisoning across agents"
	@echo "  test            Run unit and integration tests"
	@echo "  clean           Removed cached build artifacts"

venv:
	python3 -m venv $(VENV)

install: venv
	$(PIP) install -r requirements.txt
	$(PIP) install -e .

analyze:
	$(PYTHON) src/cli.py analyze --scandir ./artifacts --output reports/analysis.md

validate:
	$(PYTHON) src/cli.py validate --config config/default_config.yaml

report:
	$(PYTHON) src/cli.py report --output reports/cache_health_report.md

detect-poison:
	$(PYTHON) src/cli.py detect-poison --scandir ./artifacts

test:
	$(PYTHON) -m pytest tests/ --cov=src

clean:
	rm -rf build/ dist/ *.egg-info/ reports/ $(VENV)
	find . -type d -name "__pycache__" -exec rm -rf {} +

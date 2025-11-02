.PHONY: help install setup jupyter lab clean format lint test

help:
	@echo "Available commands:"
	@echo "  make install    - Install dependencies"
	@echo "  make setup      - Create virtual environment and install dependencies"
	@echo "  make jupyter    - Start Jupyter Notebook"
	@echo "  make lab        - Start JupyterLab"
	@echo "  make clean      - Remove generated files and caches"
	@echo "  make format     - Format code with black and isort"
	@echo "  make lint       - Run flake8 linter"
	@echo "  make test       - Run tests"

install:
	pip install -r requirements.txt

setup:
	python -m venv venv
	@echo "Virtual environment created. Activate it with:"
	@echo "  source venv/bin/activate  (Linux/Mac)"
	@echo "  venv\\Scripts\\activate     (Windows)"
	@echo "Then run: make install"

jupyter:
	jupyter notebook

lab:
	jupyter lab

clean:
	find . -type d -name "__pycache__" -exec rm -rf {} +
	find . -type d -name ".ipynb_checkpoints" -exec rm -rf {} +
	find . -type f -name "*.pyc" -delete
	find . -type f -name "*.pyo" -delete
	find . -type f -name "*.log" -delete

format:
	black notebooks/ src/ tests/
	isort notebooks/ src/ tests/

lint:
	flake8 src/ tests/ --max-line-length=88 --extend-ignore=E203,W503

test:
	pytest tests/ -v

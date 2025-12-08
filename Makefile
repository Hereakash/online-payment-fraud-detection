.PHONY: help install install-dev run test lint format clean docker-build docker-run validate

help:
	@echo "Available commands:"
	@echo "  make install       - Install production dependencies"
	@echo "  make install-dev   - Install development dependencies"
	@echo "  make run          - Run the Streamlit application"
	@echo "  make test         - Run tests"
	@echo "  make lint         - Run linters"
	@echo "  make format       - Format code with black"
	@echo "  make clean        - Remove generated files"
	@echo "  make docker-build - Build Docker image"
	@echo "  make docker-run   - Run Docker container"
	@echo "  make validate     - Validate setup"

install:
	pip install -r requirements.txt

install-dev:
	pip install -r requirements.txt -r requirements-dev.txt

run:
	streamlit run app.py

test: install-dev
	pytest

lint:
	flake8 app.py validate_setup.py
	pylint app.py validate_setup.py

format:
	black app.py validate_setup.py
	isort app.py validate_setup.py

clean:
	rm -rf __pycache__
	rm -rf .pytest_cache
	rm -rf .coverage
	rm -rf htmlcov
	rm -rf *.egg-info
	rm -rf build
	rm -rf dist
	find . -type f -name "*.pyc" -delete
	find . -type d -name "__pycache__" -delete

docker-build:
	docker build -t fraud-detection .

docker-run:
	docker run -p 8501:8501 fraud-detection

docker-compose-up:
	docker-compose up -d

docker-compose-down:
	docker-compose down

validate:
	python validate_setup.py

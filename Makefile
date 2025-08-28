SHELL := /bin/bash

.PHONY: install run test lint fmt

install:
	python -m venv .venv && . .venv/bin/activate && pip install -r requirements.txt

run:
	uvicorn src.api_gateway.main:app --reload

test:
	python -m pytest -q

fmt:
	python -m pip install ruff black && ruff check --fix src tests && black src tests

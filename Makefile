.DEFAULT_GOAL := help

.PHONY: help install dev backend-dev frontend-dev test lint format check

help:
	@printf '%s\n' \
		'install        Install backend (uv) and frontend (npm) dependencies' \
		'dev            Run the API on :8000 and Vite on :5173' \
		'backend-dev    Run only the API' \
		'frontend-dev   Run only Vite' \
		'test           Run backend and frontend tests' \
		'lint           Ruff, ESLint, Prettier, and tsc' \
		'format         Format both sides' \
		'check          Lint, test, and build the frontend'

install:
	cd backend && uv sync --all-groups
	cd frontend && npm install

dev:
	./scripts/dev.sh

backend-dev:
	cd backend && uv run uvicorn app.main:app --reload --host 127.0.0.1 --port 8000

frontend-dev:
	cd frontend && npm run dev

test:
	cd backend && uv run pytest
	cd frontend && npm test

lint:
	cd backend && uv run ruff check . && uv run ruff format --check .
	cd frontend && npm run lint && npm run format:check && npm run typecheck

format:
	cd backend && uv run ruff format . && uv run ruff check --fix .
	cd frontend && npm run format && npm run lint:fix

check: lint test
	cd frontend && npm run build

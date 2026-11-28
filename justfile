# List recipes
default:
    @just --list

# Install backend and frontend dependencies
install:
    cd backend && uv sync --all-groups
    cd frontend && npm install

# Run the API on :8000 and Vite on :5173
dev:
    ./scripts/dev.sh

# Run only the API
backend-dev:
    cd backend && uv run uvicorn app.main:app --reload --host 127.0.0.1 --port 8000

# Run only Vite
frontend-dev:
    cd frontend && npm run dev

# Run backend and frontend tests
test: test-backend test-frontend

# Run backend tests
test-backend:
    cd backend && uv run pytest

# Run frontend tests
test-frontend:
    cd frontend && npm test

# Lint and typecheck both sides
lint: lint-imports lint-backend lint-frontend

# Ruff and Pyright
lint-backend:
    cd backend && uv run ruff check . && uv run ruff format --check . && uv run pyright

# Import direction: routes -> services -> repositories -> domain
lint-imports:
    cd backend && uv run lint-imports

# Biome and tsc
lint-frontend:
    cd frontend && npm run lint && npm run typecheck

# Format both sides
format:
    cd backend && uv run ruff format . && uv run ruff check --fix .
    cd frontend && npm run format

# Install Chromium and its OS libraries for Playwright MCP
setup-browser:
    npx --yes playwright install --with-deps chromium

# Production build of the frontend
build:
    cd frontend && npm run build

# Lint, test, and build the frontend
check: lint test build

# List recipes
default:
    @just --list

# Install backend, frontend, and root hook dependencies
install:
    cd backend && uv sync --all-groups
    cd frontend && npm install
    npm install

# Install dependencies and git hooks (lefthook -> .git/hooks)
setup: install
    npx lefthook install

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

# Regenerate frontend API types from the FastAPI schema
gen-api:
    cd backend && uv run python -m scripts.export_openapi ../frontend/src/api/generated/openapi.json
    ./node_modules/.bin/openapi-typescript frontend/src/api/generated/openapi.json -o frontend/src/api/generated/schema.ts --alphabetize --empty-objects-unknown --root-types --root-types-no-schema-prefix --root-types-keep-casing
    cd frontend && ./node_modules/.bin/biome check --write src/api/generated/schema.ts

# Fail when generated API types differ from the FastAPI schema
check-api: gen-api
    git diff --exit-code -- frontend/src/api/generated/schema.ts
    @test -z "$(git status --porcelain --untracked-files=all -- frontend/src/api/generated/schema.ts)"

# Lint, test, build, and confirm generated API types
check: lint test build check-api

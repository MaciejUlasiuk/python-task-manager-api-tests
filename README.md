# Task Manager API and Test Suite

This repository contains a small backend project and a separate automated test suite built around it.

The backend is a FastAPI task manager with authentication, refresh tokens, task ownership, assignment, pagination, OpenAPI docs and a PostgreSQL Docker setup. The test suite covers the API from the outside and also includes a few Playwright checks for a simple HTML page.

## Repository Structure

- `project_1_task_manager_api` - FastAPI backend with PostgreSQL support
- `project_3_automated_tests` - API tests, E2E tests and a short test report

## Run The API

```bash
cd project_1_task_manager_api
docker compose up --build
```

The API documentation is available at:

```text
http://localhost:8000/docs
```

If port `8000` is already taken, use another one:

```powershell
$env:API_PORT=8001
docker compose up --build
```

Then open:

```text
http://localhost:8001/docs
```

## Run Backend Tests

From the repository root:

```bash
pip install -r project_1_task_manager_api/requirements.txt -r project_3_automated_tests/requirements.txt
pytest project_1_task_manager_api/tests -q
pytest project_3_automated_tests/api_tests -q
```

## Run E2E Tests

```bash
cd project_3_automated_tests/e2e
npm ci
npx playwright install chromium
npm test
```

## Current Test Status

```text
Task Manager API tests: 13 passed
Extended API tests: 24 passed
Playwright E2E tests: 4 passed
```

## Notes

The API creates database tables on startup, which keeps the project simple to run locally. For a production setup, migrations would be a better fit.

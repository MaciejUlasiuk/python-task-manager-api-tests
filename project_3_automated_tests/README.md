# Automated Tests

This project contains tests for the Task Manager API and a small Playwright E2E setup for a static HTML page.

## Scope

- successful API flows
- validation and authentication errors
- pagination checks
- permission checks
- Playwright E2E tests for a simple task page
- short report describing the structure and approach

## Structure

- `api_tests` - backend API tests
- `e2e` - Playwright tests and the demo HTML page
- `report` - test report and repository notes

## API Tests

Install the Python dependencies:

```bash
pip install -r requirements.txt
```

Run the tests:

```bash
pytest api_tests -q
```

The API tests use FastAPI's test client and an isolated SQLite database, so the Docker database is not required for this part.

## E2E Tests

```bash
cd e2e
npm ci
npx playwright install chromium
npm test
```

The `npm test` command starts the demo page, runs Playwright and closes the local server after the test run.

## Current Status

```text
API tests: 24 passed
E2E tests: 4 passed
```

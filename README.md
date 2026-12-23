# Task Engine

A FastAPI service that accepts a task about a code repository: the repository's URL and a goal, such as "find why the tests are failing". The plan is to run each task in the background with an agent that has a fixed step limit.

Right now the API validates a task and returns an ID for it. It does not store or run tasks yet.

## Setup

Requires Python 3.14 or newer.

```bash
git clone https://github.com/keerthana-nc/Task-Engine.git
cd Task-Engine
python3.14 -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
pre-commit install
```

The virtual environment has to be named `.venv`, because the mypy hook runs `.venv/bin/mypy`.

## Run

```bash
uvicorn app.main:app --reload
```

The API runs at http://127.0.0.1:8000, with interactive docs at http://127.0.0.1:8000/docs.

## API

### `GET /health`

Returns `{"status": "ok"}`.

### `POST /tasks`

| Field | Type | Rules |
| --- | --- | --- |
| `repo_url` | string | required, valid HTTP or HTTPS URL |
| `goal` | string | required, 1 to 2000 characters after leading and trailing spaces are removed |

```bash
curl -X POST http://127.0.0.1:8000/tasks \
  -H "Content-Type: application/json" \
  -d '{"repo_url": "https://github.com/example/project", "goal": "Find why the tests are failing"}'
```

Returns `202 Accepted`. The `task_id` is different every time:

```json
{"task_id": "1c0f7f0e-3a53-4d0e-9a53-6c1f1e0b7a42", "status": "queued"}
```

It returns 202 instead of 200 because the work is meant to happen after the response is sent. Invalid input returns 422 with the field that failed.

## Checks

```bash
pytest
ruff check .
ruff format --check .
mypy app tests
```

The pre-commit hooks run ruff and mypy on every commit. They do not run pytest.

## Layout

```
app/main.py            routes
app/schemas.py         request and response models
tests/                 one test file per endpoint
pyproject.toml         dependencies and tool settings
.pre-commit-config.yaml
```

## Planned

- [ ] Store tasks in PostgreSQL and run them from a background queue
- [ ] Agent as a state machine with a step limit and typed tool inputs
- [ ] CI on GitHub Actions, including checks on the agent's output quality
- [ ] Logging, tracing and deployment to AWS

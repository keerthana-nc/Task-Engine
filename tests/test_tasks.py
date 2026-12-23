# test task -> commit -> PR -> phase 1 done.

from uuid import UUID

from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_create_task() -> None:
    r = client.post(
        "/tasks",
        json={
            "repo_url": "https://github.com/example/project",
            "goal": "Find why the tests are failing",
        },
    )

    assert r.status_code == 202
    assert r.json()["status"] == "queued"
    UUID(r.json()["task_id"])  # raises ValueError if it is not a valid UUID


def test_create_task_invalid_url() -> None:
    r = client.post(
        "/tasks",
        json={
            "repo_url": "invalid-url",
            "goal": "Find why the tests are failing",
        },
    )

    assert r.status_code == 422


def test_create_task_empty_goal() -> None:
    r = client.post(
        "/tasks",
        json={
            "repo_url": "https://github.com/example/project",
            "goal": "",
        },
    )

    assert r.status_code == 422


def test_create_task_goal_too_long() -> None:
    r = client.post(
        "/tasks",
        json={
            "repo_url": "https://github.com/example/project",
            "goal": "a" * 2001,
        },
    )

    assert r.status_code == 422


def test_create_task_goal_only_spaces() -> None:
    r = client.post(
        "/tasks",
        json={
            "repo_url": "https://github.com/example/project",
            "goal": "   ",
        },
    )

    assert r.status_code == 422


def test_create_task_missing_goal() -> None:
    r = client.post(
        "/tasks",
        json={
            "repo_url": "https://github.com/example/project",
        },
    )

    assert r.status_code == 422


"""
while testing create_task we shld give data in the format of TaskRequest that takes URL and goal

class TaskRequest(BaseModel):  # what the client knows
    repo_url: HttpUrl
    goal: str = Field(min_length=1, max_length=2000)

You're thinking that since a POST request takes a URL and a JSON body, the URL requirement of TaskRequest is already satisfied by /tasks.

There are actually two different URLs involved in your application, serving two completely different purposes.

| Information | Example | Purpose |

| Endpoint URL | `http://localhost:8000/tasks` | Where should I send my request? |
| Repository URL | `https://github.com/example/project` | Which project should your engine work on? |
| Goal | `"Find why the tests are failing"` | What should your engine do with that project? |

"""

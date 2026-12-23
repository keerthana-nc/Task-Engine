from uuid import uuid4

from fastapi import FastAPI

from app.schemas import TaskRequest, TaskResponse

app = FastAPI()


@app.get("/health")
def health() -> dict[str, str]:  # for mypy checks and FastAPI
    return {"status": "ok"}


@app.post("/tasks", response_model=TaskResponse, status_code=202)
def create_task(task: TaskRequest) -> TaskResponse:
    return TaskResponse(task_id=uuid4(), status="queued")

from fastapi import FastAPI

app = FastAPI()


@app.get("/health")
def health() -> dict[str, str]:  # for mypy checks and FastAPI
    return {"status": "ok"}

from fastapi.testclient import TestClient 
# TestClient calls your FastAPI app directly

from app.main import app

client = TestClient(app)

def test_health() -> None:          # line 1: add  -> None
    r = client.get("/health")
    assert r.status_code == 200
    assert r.json() == {"status": "ok"}   # new line: check the body

'''
Here's what each piece does:

-> None says the function returns nothing. mypy needs it.
r.json() turns the response body into a Python dict, and == checks it matches exactly.

'''



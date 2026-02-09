from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_health():
    r = client.get("/health")
    assert r.status_code == 200
    assert r.json()["status"] == "running"


def test_summarize_ok():
    r = client.post("/summarize",json={"text":"1 2 3 4 5 6 7 8 9 ten"})
    assert r.status_code == 200
    body = r.json()
    assert "summary" in body
    assert isinstance(body["summary"],str)
    assert len(body["summary"]) > 0

def test_summarize_empty_text():
    r = client.post("/summarize",json={"text": " "})
    assert r.status_code == 400
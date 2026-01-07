from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_root():
    response = client.get("/")
    assert response.status_code == 200
    assert "message" in response.json()


def test_health():
    response = client.get("/api/health")
    assert response.status_code == 200
    assert response.json()["status"] == "UP"


def test_recommendations_health():
    response = client.get("/api/recommendations/health")
    assert response.status_code == 200
    assert response.json()["status"] == "UP"

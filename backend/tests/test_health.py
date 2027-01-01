"""Tests for the health and root endpoints."""

from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_root_endpoint_returns_welcome_message() -> None:
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "NexusIQ API is running"}


def test_health_endpoint_returns_ok() -> None:
    response = client.get("/api/v1/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}

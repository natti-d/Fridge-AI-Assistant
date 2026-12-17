"""Smoke tests for FastAPI initialization and SQLAlchemy ORM tables."""

from fastapi.testclient import TestClient
from sqlalchemy import inspect

from app.core.database import engine, init_db
from app.main import app


def test_database_tables_created() -> None:
    """Ensure all core ORM tables are created in the database."""
    init_db()
    inspector = inspect(engine)
    table_names = set(inspector.get_table_names())
    expected = {
        "users",
        "fridge_items",
        "shopping_list_items",
        "recipes",
        "notifications",
        "ai_chat_messages",
    }
    assert expected.issubset(table_names)


def test_root_and_health_endpoints() -> None:
    """Verify root and /api/v1/health endpoints return 200 OK."""
    with TestClient(app) as client:
        root_resp = client.get("/")
        assert root_resp.status_code == 200
        assert "AI Fridge Assistant" in root_resp.json()["message"]

        health_resp = client.get("/api/v1/health")
        assert health_resp.status_code == 200
        payload = health_resp.json()
        assert payload["status"] == "ok"
        assert payload["database"] == "connected"

# tests/test_construction.py
import pytest
from httpx import AsyncClient
from app.main import app

@pytest.mark.asyncio
async def test_create_and_get_construction():
    async with AsyncClient(app=app, base_url="http://test") as ac:
        # Create
        payload = {
            "name": "Test Build",
            "address": "123 Test St",
            "start_date": "2024-01-01",
            "budget": 100000.0,
            "status": "planned"
        }
        r = await ac.post("/api/v1/construction/", json=payload)
        assert r.status_code == 201
        data = r.json()
        assert data["name"] == payload["name"]
        construction_id = data["id"]

        # Get
        r = await ac.get(f"/api/v1/construction/{construction_id}")
        assert r.status_code == 200
        data = r.json()
        assert data["id"] == construction_id

"""Integration-style tests for inventory routes."""
import os
import pytest
import json
from httpx import AsyncClient
from apps.api.main import app
import aioredis

REDIS_URL = os.getenv("REDIS_URL", "redis://localhost:6379/0")

@pytest.fixture(scope="module")
async def redis_client():
    r = await aioredis.from_url(REDIS_URL, encoding="utf-8", decode_responses=True)
    await r.flushdb()
    yield r
    await r.flushdb()
    await r.close()

@pytest.mark.asyncio
async def test_inventory_flow(redis_client):
    async with AsyncClient(app=app, base_url="http://test") as ac:
        headers = {}
        # add item
        resp = await ac.post("/inventory/alex/add", json={"id":"sword","name":"Iron Sword","qty":1})
        assert resp.status_code == 200
        data = resp.json()
        assert any(i["id"]=="sword" for i in data)

        # get inventory
        resp2 = await ac.get("/inventory/alex")
        assert resp2.status_code == 200
        inv = resp2.json()
        assert isinstance(inv, list)

        # remove item
        resp3 = await ac.delete("/inventory/alex/remove", params={"item_id":"sword"})
        assert resp3.status_code == 200
        inv2 = resp3.json()
        assert all(i["id"]!="sword" for i in inv2)

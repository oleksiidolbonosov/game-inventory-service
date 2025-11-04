"""Redis client dependency for FastAPI."""
from typing import AsyncGenerator
import aioredis
from apps.core.config import settings

_redis = None

async def get_redis():
    """FastAPI dependency that returns a connected Redis client."""
    global _redis
    if _redis is None:
        _redis = await aioredis.from_url(settings.REDIS_URL, encoding="utf-8", decode_responses=True)
    return _redis

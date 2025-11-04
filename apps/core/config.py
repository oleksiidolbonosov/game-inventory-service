"""Application configuration."""
import os

class Settings:
    APP_NAME = "game-inventory-service"
    REDIS_URL = os.getenv("REDIS_URL", "redis://localhost:6379/0")
    APP_SECRET = os.getenv("APP_SECRET", "change-me-in-production")
    HOST = "0.0.0.0"
    PORT = int(os.getenv("PORT", 8000))

settings = Settings()

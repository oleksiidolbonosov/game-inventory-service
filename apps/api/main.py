"""Entry point for Game Inventory Service (FastAPI)."""

from fastapi import FastAPI
from apps.api.routes import inventory
from apps.core.logger import setup_logging

setup_logging()

app = FastAPI(
    title="Game Inventory Service",
    description="Microservice for managing player inventory (demo-ready for GitHub).",
    version="1.0.0",
)

app.include_router(inventory.router, prefix="/inventory", tags=["inventory"])

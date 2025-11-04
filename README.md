# Game Inventory Service

Minimal, production-minded microservice for managing player inventory (ready to push to GitHub).

## Features
- FastAPI async service
- Redis-backed storage (JSON per-player)
- Docker + docker-compose for local development
- GitHub Actions CI for tests
- Simple, clean codebase suitable for portfolio

## Quick start

```bash
# build and run locally with docker-compose
docker-compose up --build
# API docs: http://localhost:8000/docs
```

## Endpoints
- `GET  /inventory/{player_id}` — list items
- `POST /inventory/{player_id}/add` — add or merge item
- `DELETE /inventory/{player_id}/remove?item_id=<id>` — remove item

## Tests
CI runs pytest. Locally:
```bash
pip install -r requirements.txt
pytest -q
```

## License
MIT

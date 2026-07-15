# fastapi-crud-dict

A lightweight FastAPI CRUD API that stores items in an in-memory Python dictionary instead of a real database. Built for demonstrating clean API structure: routing, request/response schemas, and a service layer, without any external database dependency.

## Features

Full CRUD for a simple item resource (name, email, description), request validation via Pydantic models, a health check endpoint, an async test suite using httpx and pytest, Docker and docker-compose support, and CI via GitHub Actions covering lint, format check, and tests across Python 3.12 and 3.13.

## Requirements

Python 3.12+.

## Installation

```
pip install -e ".[dev]"
```

Or with uv (https://github.com/astral-sh/uv):

```
uv sync --dev
```

## Running the API

```
uvicorn app.main:app --reload
```

The API will be available at http://localhost:8000, with interactive docs at http://localhost:8000/docs.

## API Endpoints

```
GET    /                 Health check
POST   /items/           Create an item
GET    /items/           List all items
GET    /items/{id}       Get a single item
PATCH  /items/{id}       Partially update an item
DELETE /items/{id}       Delete an item
```

## Running Tests

```
pytest tests/ -v
```

Or with tox, runs tests across Python 3.11/3.12 plus lint:

```
tox
```

## Docker

```
docker compose up --build
```

Note: this requires a .env file in the project root. See app/config.py for available settings; all have defaults, so an empty .env file works.

## Linting

```
ruff check .
ruff format --check .
```

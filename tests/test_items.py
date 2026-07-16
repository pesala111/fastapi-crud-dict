import pytest
from httpx import AsyncClient, ASGITransport
from app.main import app
from app.database import reset_db


@pytest.fixture(autouse=True)
def clean_db():
    """Resets the database before and after every test."""
    reset_db()
    yield
    reset_db()


@pytest.fixture
async def client():
    async with AsyncClient(
        transport=ASGITransport(app=app), base_url="http://test"
    ) as ac:
        yield ac


async def test_health_check(client):
    r = await client.get("/")
    assert r.status_code == 200
    assert r.json()["status"] == "ok"


async def test_create_item(client):
    r = await client.post(
        "/items/", json={"name": "Alice", "email": "alice@example.com"}
    )
    assert r.status_code == 201
    data = r.json()
    assert data["id"] == 1
    assert data["name"] == "Alice"


async def test_get_item(client):
    await client.post("/items/", json={"name": "Bob", "email": "bob@example.com"})
    r = await client.get("/items/1")
    assert r.status_code == 200
    assert r.json()["name"] == "Bob"


async def test_get_item_not_found(client):
    r = await client.get("/items/999")
    assert r.status_code == 404


async def test_list_items(client):
    await client.post("/items/", json={"name": "Alice", "email": "a@a.com"})
    await client.post("/items/", json={"name": "Bob", "email": "b@b.com"})
    r = await client.get("/items/")
    assert r.status_code == 200
    assert len(r.json()) == 2


async def test_update_item(client):
    await client.post("/items/", json={"name": "Alice", "email": "alice@example.com"})
    r = await client.patch("/items/1", json={"name": "Alice Updated"})
    assert r.status_code == 200
    assert r.json()["name"] == "Alice Updated"


async def test_delete_item(client):
    await client.post("/items/", json={"name": "Alice", "email": "alice@example.com"})
    r = await client.delete("/items/1")
    assert r.status_code == 204
    r2 = await client.get("/items/1")
    assert r2.status_code == 404

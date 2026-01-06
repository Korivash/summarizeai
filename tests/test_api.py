import pytest
from fastapi.testclient import TestClient
from src.index import app
from src.database import Base, engine
from sqlalchemy.ext.asyncio import AsyncSession
from src.database import get_session
import asyncio


@pytest.fixture(scope="session")
def event_loop():
    loop = asyncio.get_event_loop()
    yield loop
    loop.close()


@pytest.fixture(scope="session", autouse=True)
async def create_test_database():
    # Setup
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    yield  # Tests run here

    # Teardown - drop the tables after the tests are finished
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)


@pytest.fixture
async def db_session():
    async with AsyncSession(engine) as session:
        yield session



@pytest.fixture
def client():
    return TestClient(app)


API_KEY = "your_api_key"  # Replace with a valid API key for testing


def test_create_summary_request(client: TestClient):
    response = client.post("/summarize", json={"text": "This is a test text.", "summary_length": "short", "summary_focus": "general"}, headers={"X-API-Key": API_KEY})
    assert response.status_code == 200
    data = response.json()
    assert "request_id" in data
    assert data["status"] == "pending"


def test_create_summary_request_missing_input(client: TestClient):
    response = client.post("/summarize", json={"summary_length": "short", "summary_focus": "general"}, headers={"X-API-Key": API_KEY})
    assert response.status_code == 400
    assert "Must provide at least one of: url, text, audio_url, audio_file" in response.json()["detail"]


def test_get_summary_status_not_found(client: TestClient):
    response = client.get("/summarize/nonexistent_id", headers={"X-API-Key": API_KEY})
    assert response.status_code == 404
    assert "Request not found" in response.json()["detail"]

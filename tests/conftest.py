import pytest
from httpx import ASGITransport, AsyncClient

from app.main import app
from app.routers.memory_users import reset_memory_storage


@pytest.fixture(autouse=True)
def clean_memory_storage():
    reset_memory_storage()
    yield
    reset_memory_storage()


@pytest.fixture
async def async_client():
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as client:
        yield client

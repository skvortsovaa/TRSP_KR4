import pytest


@pytest.mark.asyncio
class TestMemoryUsersAsync:
    async def test_create_user_returns_201_and_response_structure(self, async_client, faker):
        payload = {"username": faker.user_name(), "age": faker.random_int(min=18, max=80)}

        response = await async_client.post("/users", json=payload)

        assert response.status_code == 201
        body = response.json()
        assert body["id"] == 1
        assert body["username"] == payload["username"]
        assert body["age"] == payload["age"]

    async def test_get_existing_user_returns_200(self, async_client, faker):
        payload = {"username": faker.user_name(), "age": faker.random_int(min=18, max=80)}
        create_response = await async_client.post("/users", json=payload)
        user_id = create_response.json()["id"]

        response = await async_client.get(f"/users/{user_id}")

        assert response.status_code == 200
        assert response.json() == {"id": user_id, **payload}

    async def test_get_missing_user_returns_404(self, async_client):
        response = await async_client.get("/users/999")

        assert response.status_code == 404
        assert response.json()["detail"] == "User not found"

    async def test_delete_existing_user_returns_204(self, async_client, faker):
        payload = {"username": faker.user_name(), "age": faker.random_int(min=18, max=80)}
        create_response = await async_client.post("/users", json=payload)
        user_id = create_response.json()["id"]

        response = await async_client.delete(f"/users/{user_id}")

        assert response.status_code == 204
        assert response.content == b""

    async def test_repeat_delete_same_user_returns_404(self, async_client, faker):
        payload = {"username": faker.user_name(), "age": faker.random_int(min=18, max=80)}
        create_response = await async_client.post("/users", json=payload)
        user_id = create_response.json()["id"]

        first_delete = await async_client.delete(f"/users/{user_id}")
        second_delete = await async_client.delete(f"/users/{user_id}")

        assert first_delete.status_code == 204
        assert second_delete.status_code == 404
        assert second_delete.json()["detail"] == "User not found"

    async def test_create_user_with_boundary_invalid_age_returns_422(self, async_client, faker):
        payload = {"username": faker.user_name(), "age": -1}

        response = await async_client.post("/users", json=payload)

        assert response.status_code == 422
        assert response.json()["error_code"] == "VALIDATION_ERROR"

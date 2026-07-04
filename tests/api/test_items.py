from tests.conftest import create_test_token


def test_items_require_authentication(client):
    response = client.get("/api/v1/items")
    assert response.status_code == 401


def test_admin_can_create_item(client):
    token = create_test_token("admin-user", ["admin"])
    response = client.post(
        "/api/v1/items",
        headers={"Authorization": f"Bearer {token}"},
        json={
            "name": "Laptop",
            "description": "Gaming laptop",
            "price": 999.99,
            "tax": 0.2,
            "stock": 10,
            "category_id": 1,
            "tag_ids": [1, 2],
        },
    )
    assert response.status_code == 201
    body = response.json()
    assert body["name"] == "Laptop"
    assert body["category_id"] == 1

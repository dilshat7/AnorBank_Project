def test_get_user_profile(api_client):
    """Verify user data retrieval (Task 10)"""
    response = api_client.get("/users/2")
    assert response.status_code == 200
    data = response.json()["data"]
    assert data["id"] == 2
    assert "email" in data
    print(f"\n[Profile] User: {data['first_name']} {data['last_name']}")
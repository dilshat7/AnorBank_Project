def test_create_resume(api_client):
    """Resume creation (Requirement 11)"""
    payload = {"name": "morpheus", "job": "leader"}
    response = api_client.post("/users", payload)
    assert response.status_code == 201
    assert "id" in response.json()
    print(f"\n[Resume] Created with ID: {response.json()['id']}")

def test_create_resume(api_client):
    """Создание резюме (Пункт 11 ТЗ)"""
    payload = {"name": "morpheus", "job": "leader"}
    response = api_client.post("/users", payload)
    assert response.status_code == 201
    assert "id" in response.json()
    print(f"\n[Резюме] Создано с ID: {response.json()['id']}")

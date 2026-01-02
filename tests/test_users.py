def test_get_user_profile(api_client):
    """Проверка получения данных пользователя (Пункт 10 ТЗ)"""
    response = api_client.get("/users/2")
    assert response.status_code == 200
    data = response.json()["data"]
    assert data["id"] == 2
    assert "email" in data
    print(f"\n[Профиль] Пользователь: {data['first_name']} {data['last_name']}")

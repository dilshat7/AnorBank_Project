import pytest


def test_login_success(api_client):
    """
    Позитивный тест: Успешная авторизация (Пункт 7 ТЗ).
    Проверяем статус 200 и наличие токена (Пункт 8 ТЗ).
    """
    payload = {
        "email": "eve.holt@reqres.in",
        "password": "cityslicka"
    }

    response = api_client.post("/login", payload)

    # Проверки по ТЗ
    assert response.status_code == 200
    assert "token" in response.json()
    assert isinstance(response.json()["token"], str)

    print(f"\n[Успех] Статус: {response.status_code}, Токен: {response.json()['token']}")


def test_login_no_password(api_client):
    """
    Негативный тест: Попытка входа без пароля (Пункт 9 ТЗ).
    """
    payload = {"email": "sydney@flandere"}

    response = api_client.post("/login", payload)

    # Проверка на ошибку 400
    assert response.status_code == 400
    assert "error" in response.json()
    assert response.json()["error"] == "Missing password"

    print(f"\n[Негатив] Ожидаемая ошибка: {response.json()['error']}")

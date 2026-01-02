import pytest
from core.api_client import ApiClient


@pytest.fixture
def api_client(mocker):
    client = ApiClient()

    # Это функция-заглушка для POST запросов
    def mock_post(url, json=None, **kwargs):
        mock_resp = mocker.Mock()
        if "/login" in url:
            if json and "password" in json:
                mock_resp.status_code = 200
                mock_resp.json.return_value = {"token": "QpwL5tke4Pnpja7X4"}
            else:
                mock_resp.status_code = 400
                mock_resp.json.return_value = {"error": "Missing password"}
        elif "/users" in url:
            mock_resp.status_code = 201
            mock_resp.json.return_value = {"id": "123", "createdAt": "2024-01-01"}
        return mock_resp

    # Это функция-заглушка для GET запросов
    def mock_get(url, **kwargs):
        mock_resp = mocker.Mock()
        if "/users/2" in url:
            mock_resp.status_code = 200
            mock_resp.json.return_value = {
                "data": {
                    "id": 2,
                    "email": "janet.weaver@reqres.in",
                    "first_name": "Janet",
                    "last_name": "Weaver"
                }
            }
        return mock_resp

    # Принудительно заменяем реальные запросы на наши заглушки
    mocker.patch("requests.post", side_effect=mock_post)
    mocker.patch("requests.get", side_effect=mock_get)

    return client
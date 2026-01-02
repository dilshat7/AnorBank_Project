import pytest


def test_login_success(api_client):
    """
Positive test: Successful authorization (Requirement 7).
Verifies status code 200 and token presence (Requirement 8).
"""
    payload = {
        "email": "eve.holt@reqres.in",
        "password": "cityslicka"
    }

    response = api_client.post("/login", payload)

    # Requirements Check
    assert response.status_code == 200
    assert "token" in response.json()
    assert isinstance(response.json()["token"], str)

    print(f"\n[Success] Status: {response.status_code}, Token: {response.json()['token']}")


def test_login_no_password(api_client):
    """
Negative test: Login attempt without password (Requirement 9).
"""
    payload = {"email": "sydney@flandere"}

    response = api_client.post("/login", payload)

    # Bad Request status check
    assert response.status_code == 400
    assert "error" in response.json()
    assert response.json()["error"] == "Missing password"

    print(f"\n[Negative] Expected error: {response.json()['error']}")

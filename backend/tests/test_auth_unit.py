from unittest.mock import patch

from app.core.security import create_access_token, decode_access_token


def test_login_returns_jwt_with_claims(client, db_mock):
    fake_user = {
        "id_usuario": 10,
        "password_hash": "hashed",
        "rol": "ADMIN",
        "nombre_completo": "Admin User",
    }

    with patch("app.services.auth_service.auth_repository.login_usuario", return_value=fake_user) as repo_mock, patch(
        "app.services.auth_service.verify_password", return_value=True
    ):
        response = client.post("/api/v1/auth/login", data={"username": "admin", "password": "secret"})

    assert response.status_code == 200
    body = response.json()
    assert body["token_type"] == "bearer"
    assert "access_token" in body

    payload = decode_access_token(body["access_token"])
    assert payload["ID_Usuario"] == 10
    assert payload["rol"] == "ADMIN"
    assert payload["nombre_completo"] == "Admin User"
    assert "exp" in payload

    repo_mock.assert_called_once_with(db_mock, "admin")


def test_login_invalid_credentials_returns_401(client):
    with patch("app.services.auth_service.auth_repository.login_usuario", return_value=None):
        response = client.post("/api/v1/auth/login", data={"username": "bad", "password": "bad"})

    assert response.status_code == 401
    assert response.json()["detail"] == "Credenciales inválidas"


def test_protected_endpoint_without_token_returns_401(client):
    response = client.get("/api/v1/produccion/siembras")
    assert response.status_code == 401


def test_protected_endpoint_with_invalid_token_returns_401(client):
    response = client.get("/api/v1/produccion/siembras", headers={"Authorization": "Bearer invalid.token.value"})
    assert response.status_code == 401
    assert "detail" in response.json()


def test_protected_endpoint_with_expired_token_returns_401(client):
    token = create_access_token(
        data={"ID_Usuario": 1, "rol": "ADMIN", "nombre_completo": "Admin"},
        expires_delta=__import__("datetime").timedelta(minutes=-5),
    )
    response = client.get("/api/v1/produccion/siembras", headers={"Authorization": f"Bearer {token}"})
    assert response.status_code == 401
    assert response.json()["detail"] in {"El token ha expirado", "No se pudieron validar las credenciales"}

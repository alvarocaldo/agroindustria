from unittest.mock import patch

from tests.conftest import auth_headers


def test_registrar_entrega_ok(client):
    payload = {
        "ID_Programa": "PRG001",
        "ID_Beneficiario": "BEN001",
        "Raciones": 10,
        "Fecha_Entrega": "2026-03-01",
    }
    created = {**payload, "ID_Entrega": "E001"}
    with patch("app.services.social_service.social_repository.create_entrega", return_value=created) as repo_mock:
        response = client.post("/api/v1/social/entregas", json=payload, headers=auth_headers(rol="RESP_SOCIAL"))

    assert response.status_code == 201
    assert response.json()["ID_Entrega"] == "E001"
    repo_mock.assert_called_once()


def test_registrar_entrega_admin_ok(client):
    payload = {"ID_Programa": "PRG001", "ID_Beneficiario": "BEN001", "Raciones": 1, "Fecha_Entrega": "2026-03-01"}
    with patch("app.services.social_service.social_repository.create_entrega", return_value={**payload, "ID_Entrega": "E002"}):
        response = client.post("/api/v1/social/entregas", json=payload, headers=auth_headers(rol="ADMIN"))
    assert response.status_code == 201


def test_registrar_entrega_id_opcional_autogenerado(client):
    payload = {"ID_Entrega": None, "ID_Programa": "PRG001", "ID_Beneficiario": "BEN001", "Raciones": 5, "Fecha_Entrega": "2026-03-01"}
    created = {"ID_Entrega": "E-AUTO", "ID_Programa": "PRG001", "ID_Beneficiario": "BEN001", "Raciones": 5, "Fecha_Entrega": "2026-03-01"}
    with patch("app.services.social_service.social_repository.create_entrega", return_value=created):
        response = client.post("/api/v1/social/entregas", json=payload, headers=auth_headers(rol="ADMIN"))
    assert response.status_code == 201
    assert response.json()["ID_Entrega"] == "E-AUTO"


def test_registrar_entrega_sin_token_401(client):
    response = client.post("/api/v1/social/entregas", json={})
    assert response.status_code == 401


def test_registrar_entrega_rol_sin_permiso_403(client):
    payload = {"ID_Programa": "PRG001", "ID_Beneficiario": "BEN001", "Raciones": 1, "Fecha_Entrega": "2026-03-01"}
    response = client.post("/api/v1/social/entregas", json=payload, headers=auth_headers(rol="JEFE_COMERCIAL"))
    assert response.status_code == 403


def test_registrar_entrega_datos_invalidos_422(client):
    payload = {"ID_Programa": "PRG001"}  # faltan campos requeridos
    response = client.post("/api/v1/social/entregas", json=payload, headers=auth_headers(rol="ADMIN"))
    assert response.status_code == 422

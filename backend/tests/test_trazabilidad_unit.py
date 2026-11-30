from unittest.mock import patch

from tests.conftest import auth_headers


def test_trazabilidad_ok_roles_permitidos(client):
    rows = [{"producto": "Papa", "cantidad": 10, "fundo": "F1", "lote": "L1", "fecha_siembra": "2026-01-01"}]
    for rol in ["ADMIN", "GERENTE", "JEFE_COMERCIAL"]:
        with patch(
            "app.services.trazabilidad_service.trazabilidad_repository.obtener_trazabilidad_pedido",
            return_value=rows,
        ):
            response = client.get("/api/v1/trazabilidad/pedido/P001", headers=auth_headers(rol=rol))
        assert response.status_code == 200
        assert isinstance(response.json(), list)
        assert response.json()[0]["producto"] == "Papa"


def test_trazabilidad_sin_token_401(client):
    response = client.get("/api/v1/trazabilidad/pedido/P001")
    assert response.status_code == 401


def test_trazabilidad_rol_sin_permiso_403(client):
    response = client.get("/api/v1/trazabilidad/pedido/P001", headers=auth_headers(rol="RESP_SOCIAL"))
    assert response.status_code == 403


def test_trazabilidad_no_encontrada_404(client):
    with patch(
        "app.services.trazabilidad_service.trazabilidad_repository.obtener_trazabilidad_pedido",
        return_value=[],
    ):
        response = client.get("/api/v1/trazabilidad/pedido/NOEXISTE", headers=auth_headers(rol="ADMIN"))

    assert response.status_code == 404
    assert "No se encontró trazabilidad" in response.json()["detail"]

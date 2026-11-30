from unittest.mock import patch

from tests.conftest import auth_headers


def test_registrar_pedido_ok(client):
    payload = {
        "id_pedido": "P001",
        "id_cliente": "C001",
        "detalles": [{"id_detalle": "D001", "id_producto": "PROD1", "id_siembra": "S001", "cantidad": 10}],
    }
    expected = {"mensaje": "Pedido registrado correctamente", "resultado": {"success": True, "id_pedido": "P001", "mensaje": "Pedido registrado correctamente"}}

    with patch("app.services.comercial_service.comercial_repository.registrar_pedido_completo", return_value=expected["resultado"]) as repo_mock:
        response = client.post("/api/v1/comercial/pedidos", json=payload, headers=auth_headers(rol="ADMIN", user_id=7))

    assert response.status_code == 201
    assert response.json()["mensaje"] == "Pedido registrado correctamente"
    repo_mock.assert_called_once()
    _, kwargs = repo_mock.call_args
    assert kwargs["id_usuario"] == 7
    assert kwargs["id_cliente"] == "C001"
    assert len(kwargs["detalles"]) == 1


def test_registrar_pedido_jefe_comercial_ok(client):
    payload = {"id_cliente": "C001", "detalles": [{"id_producto": "PROD1", "id_siembra": "S001", "cantidad": 1}]}
    with patch(
        "app.services.comercial_service.comercial_repository.registrar_pedido_completo",
        return_value={"success": True, "id_pedido": "P002", "mensaje": "Pedido registrado correctamente"},
    ):
        response = client.post("/api/v1/comercial/pedidos", json=payload, headers=auth_headers(rol="JEFE_COMERCIAL"))

    assert response.status_code == 201


def test_registrar_pedido_sin_token_401(client):
    response = client.post("/api/v1/comercial/pedidos", json={"id_cliente": "C1", "detalles": [{"x": 1}]})
    assert response.status_code == 401


def test_registrar_pedido_rol_sin_permiso_403(client):
    response = client.post(
        "/api/v1/comercial/pedidos",
        json={"id_cliente": "C1", "detalles": [{"id_producto": "P1", "id_siembra": "S1", "cantidad": 1}]},
        headers=auth_headers(rol="JEFE_PRODUCCION"),
    )
    assert response.status_code == 403


def test_registrar_pedido_sin_detalles_400(client):
    payload = {"id_cliente": "C001", "detalles": []}
    with patch("app.services.comercial_service.comercial_repository.registrar_pedido_completo") as repo_mock:
        response = client.post("/api/v1/comercial/pedidos", json=payload, headers=auth_headers(rol="ADMIN"))

    assert response.status_code == 400
    assert "al menos un detalle" in response.json()["detail"]
    repo_mock.assert_not_called()


def test_registrar_pedido_datos_invalidos_422(client):
    payload = {"detalles": [{"id_producto": "P1"}]}  # falta id_cliente
    response = client.post("/api/v1/comercial/pedidos", json=payload, headers=auth_headers(rol="ADMIN"))
    assert response.status_code == 422

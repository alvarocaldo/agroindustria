from unittest.mock import patch

import pytest
from tests.conftest import auth_headers


ENTIDADES = [
    ("lotes", {"id_fundo": "F1", "nombre_lote": "Lote 1", "hectareas": "1.5"}, {"id_lote": "L1", "id_fundo": "F1", "nombre_lote": "Lote 1", "hectareas": "1.5"}, "ADMIN", "JEFE_PRODUCCION"),
    ("categorias", {"nombre_categoria": "Tuberculos"}, {"id_categoria": "CAT1", "nombre_categoria": "Tuberculos"}, "ADMIN", "JEFE_COMERCIAL"),
    ("productos", {"nombre_producto": "Papa", "id_categoria": "CAT1", "precio_unit": "2.5"}, {"id_producto": "P1", "nombre_producto": "Papa", "id_categoria": "CAT1", "precio_unit": "2.5"}, "ADMIN", "JEFE_COMERCIAL"),
    ("clientes", {"nombre_cliente": "Cliente A", "pais": "PE"}, {"id_cliente": "C1", "nombre_cliente": "Cliente A", "pais": "PE"}, "ADMIN", "JEFE_COMERCIAL"),
    ("programas", {"nombre_programa": "Programa 1"}, {"id_programa": "PR1", "nombre_programa": "Programa 1"}, "ADMIN", "RESP_SOCIAL"),
    ("beneficiarios", {"nombre_beneficiario": "B1", "tipo_beneficiario": "Familia"}, {"id_beneficiario": "B1", "nombre_beneficiario": "B1", "tipo_beneficiario": "Familia"}, "ADMIN", "RESP_SOCIAL"),
]


@pytest.mark.parametrize("entidad,create_payload,created,_admin,rol_permitido", ENTIDADES)
def test_listar_maestro_requiere_auth_y_retorna_lista(client, entidad, create_payload, created, _admin, rol_permitido):
    with patch("app.services.maestros_service.maestros_repository.listar_activos", return_value=[created]) as repo_mock:
        response = client.get(f"/api/v1/maestros/{entidad}", headers=auth_headers(rol="GERENTE"))

    assert response.status_code == 200
    assert isinstance(response.json(), list)
    repo_mock.assert_called_once()


@pytest.mark.parametrize("entidad,create_payload,created,_admin,rol_permitido", ENTIDADES)
def test_crear_maestro_rol_permitido_ok(client, entidad, create_payload, created, _admin, rol_permitido):
    with patch("app.services.maestros_service.maestros_repository.crear", return_value=created):
        response = client.post(f"/api/v1/maestros/{entidad}", json=create_payload, headers=auth_headers(rol=rol_permitido))

    assert response.status_code == 201
    assert response.json() == created


@pytest.mark.parametrize("entidad,create_payload,created,_admin,rol_permitido", ENTIDADES)
def test_crear_maestro_admin_ok(client, entidad, create_payload, created, _admin, rol_permitido):
    with patch("app.services.maestros_service.maestros_repository.crear", return_value=created):
        response = client.post(f"/api/v1/maestros/{entidad}", json=create_payload, headers=auth_headers(rol="ADMIN"))
    assert response.status_code == 201


@pytest.mark.parametrize("entidad", [e[0] for e in ENTIDADES])
def test_maestro_get_sin_token_401(client, entidad):
    response = client.get(f"/api/v1/maestros/{entidad}")
    assert response.status_code == 401


@pytest.mark.parametrize("entidad,create_payload,created,_admin,rol_permitido", ENTIDADES)
def test_crear_maestro_sin_permiso_403(client, entidad, create_payload, created, _admin, rol_permitido):
    # GERENTE no tiene permiso de escritura en ningún maestro
    response = client.post(f"/api/v1/maestros/{entidad}", json=create_payload, headers=auth_headers(rol="GERENTE"))
    assert response.status_code == 403


@pytest.mark.parametrize("entidad", [e[0] for e in ENTIDADES])
def test_crear_maestro_datos_invalidos_422(client, entidad):
    response = client.post(f"/api/v1/maestros/{entidad}", json={}, headers=auth_headers(rol="ADMIN"))
    assert response.status_code == 422


def test_crear_maestro_duplicado_retorna_400(client):
    from sqlalchemy.exc import IntegrityError

    class DummyOrig(Exception):
        pgcode = "23505"

    exc = IntegrityError("insert", {}, DummyOrig("duplicate"))
    with patch("app.services.maestros_service.maestros_repository.crear", side_effect=exc):
        response = client.post(
            "/api/v1/maestros/categorias",
            json={"nombre_categoria": "Duplicada"},
            headers=auth_headers(rol="ADMIN"),
        )

    assert response.status_code == 400
    assert "Ya existe" in response.json()["detail"]

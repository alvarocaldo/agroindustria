from unittest.mock import patch

import sqlalchemy

from tests.conftest import auth_headers


def test_listar_siembras_admin_ok(client):
    rows = [
        {
            "ID_Siembra": "S001",
            "ID_Lote": "L001",
            "ID_Variedad": "V001",
            "ID_Campana": "C001",
            "Fecha_Siembra": "2026-01-01",
            "Fecha_Cosecha": None,
            "Kg_Cosechados": None,
            "activo": True,
        }
    ]
    with patch("app.services.produccion_service.produccion_repository.listar_siembras", return_value=rows) as repo_mock:
        response = client.get("/api/v1/produccion/siembras", headers=auth_headers(rol="ADMIN"))

    assert response.status_code == 200
    assert response.json()[0]["ID_Siembra"] == "S001"
    repo_mock.assert_called_once()


def test_crear_siembra_jefe_produccion_ok(client):
    payload = {
        "ID_Lote": "L001",
        "ID_Variedad": "V001",
        "ID_Campana": "C001",
        "Fecha_Siembra": "2026-01-01",
        "activo": True,
    }
    created = {**payload, "ID_Siembra": "S001", "Fecha_Cosecha": None, "Kg_Cosechados": None}
    with patch("app.services.produccion_service.produccion_repository.create_siembra", return_value=created):
        response = client.post("/api/v1/produccion/siembras", json=payload, headers=auth_headers(rol="JEFE_PRODUCCION"))

    assert response.status_code == 201
    assert response.json()["ID_Siembra"] == "S001"


def test_registrar_cosecha_ok(client):
    payload = {"fecha_cosecha": "2026-02-01", "kg_cosechados": 1234.5}
    repo_result = {"id_siembra": "S001", "kg_cosechados": 1234.5}
    with patch("app.services.produccion_service.produccion_repository.registrar_cosecha", return_value=repo_result):
        response = client.patch(
            "/api/v1/produccion/siembras/S001/cosecha",
            json=payload,
            headers=auth_headers(rol="ADMIN"),
        )

    assert response.status_code == 200
    body = response.json()
    assert body["mensaje"] == "Cosecha registrada correctamente"
    assert body["resultado"]["id_siembra"] == "S001"


def test_produccion_sin_token_retorna_401(client):
    response = client.get("/api/v1/produccion/siembras")
    assert response.status_code == 401


def test_produccion_rol_sin_permiso_retorna_403(client):
    response = client.get("/api/v1/produccion/siembras", headers=auth_headers(rol="GERENTE"))
    assert response.status_code == 403
    assert "permisos" in response.json()["detail"].lower()


def test_crear_siembra_datos_invalidos_retorna_422(client):
    payload = {
        "ID_Lote": "L001",
        # Falta ID_Variedad, ID_Campana, Fecha_Siembra
    }
    response = client.post("/api/v1/produccion/siembras", json=payload, headers=auth_headers(rol="ADMIN"))
    assert response.status_code == 422


def test_cosecha_datos_invalidos_retorna_422(client):
    payload = {"fecha_cosecha": "no-es-fecha", "kg_cosechados": "abc"}
    response = client.patch(
        "/api/v1/produccion/siembras/S001/cosecha",
        json=payload,
        headers=auth_headers(rol="ADMIN"),
    )
    assert response.status_code == 422


def test_produccion_repository_usa_sqlalchemy_text_sin_orm(db_mock):
    from app.repositories import produccion_repository
    from app.schemas.produccion import SiembraCreate

    # create_siembra
    db_mock.execute.return_value.mappings.return_value.first.return_value = {
        "id_siembra": "S001",
        "id_lote": "L001",
        "id_variedad": "V001",
        "id_campana": "C001",
        "fecha_siembra": "2026-01-01",
        "fecha_cosecha": None,
        "kg_cosechados": None,
        "activo": True,
    }
    siembra = SiembraCreate(
        ID_Lote="L001",
        ID_Variedad="V001",
        ID_Campana="C001",
        Fecha_Siembra="2026-01-01",
    )
    produccion_repository.create_siembra(db_mock, siembra)
    create_arg = db_mock.execute.call_args_list[0][0][0]
    assert isinstance(create_arg, sqlalchemy.sql.elements.TextClause)
    assert "INSERT INTO siembras_cosechas" in str(create_arg)

    # listar_siembras
    db_mock.execute.return_value.mappings.return_value.all.return_value = []
    produccion_repository.listar_siembras(db_mock)
    list_arg = db_mock.execute.call_args_list[1][0][0]
    assert isinstance(list_arg, sqlalchemy.sql.elements.TextClause)
    assert "FROM siembras_cosechas" in str(list_arg)

    # registrar_cosecha
    db_mock.execute.return_value.mappings.return_value.first.return_value = {"id_siembra": "S001"}
    produccion_repository.registrar_cosecha(db_mock, "S001", "2026-02-01", 10.0)
    cosecha_arg = db_mock.execute.call_args_list[2][0][0]
    assert isinstance(cosecha_arg, sqlalchemy.sql.elements.TextClause)
    assert "registrar_cosecha" in str(cosecha_arg)

    # Sin uso de ORM Session CRUD
    assert not db_mock.add.called
    assert not db_mock.query.called

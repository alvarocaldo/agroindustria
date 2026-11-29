from datetime import date

from sqlalchemy import text

from app.schemas.produccion import SiembraCreate


_MAP_RESPUESTA = {
    "id_siembra": "ID_Siembra",
    "id_lote": "ID_Lote",
    "id_variedad": "ID_Variedad",
    "id_campana": "ID_Campana",
    "fecha_siembra": "Fecha_Siembra",
    "fecha_cosecha": "Fecha_Cosecha",
    "kg_cosechados": "Kg_Cosechados",
    "activo": "activo",
}

_COLUMNAS_INSERT = (
    "id_lote",
    "id_variedad",
    "id_campana",
    "fecha_siembra",
    "fecha_cosecha",
    "kg_cosechados",
    "activo",
)

_COLUMNAS_RESPUESTA = (
    "id_siembra",
    "id_lote",
    "id_variedad",
    "id_campana",
    "fecha_siembra",
    "fecha_cosecha",
    "kg_cosechados",
    "activo",
)


def _id_opcional(valor) -> str | None:
    """Normaliza IDs vacíos a None para que no se incluyan en el INSERT."""
    if valor is None:
        return None
    texto = str(valor).strip()
    return texto or None


def create_siembra(db, siembra_in: SiembraCreate) -> dict:
    datos = {
        "id_lote": siembra_in.ID_Lote,
        "id_variedad": siembra_in.ID_Variedad,
        "id_campana": siembra_in.ID_Campana,
        "fecha_siembra": siembra_in.Fecha_Siembra,
        "fecha_cosecha": siembra_in.Fecha_Cosecha,
        "kg_cosechados": siembra_in.Kg_Cosechados,
        "activo": siembra_in.activo if siembra_in.activo is not None else True,
    }

    id_siembra = _id_opcional(siembra_in.ID_Siembra)
    columnas_insert = list(_COLUMNAS_INSERT)
    if id_siembra is not None:
        datos["id_siembra"] = id_siembra
        columnas_insert.append("id_siembra")

    columnas_sql = ", ".join(columnas_insert)
    marcadores_sql = ", ".join(f":{columna}" for columna in columnas_insert)
    retorno_sql = ", ".join(_COLUMNAS_RESPUESTA)
    sentencia = text(
        f"INSERT INTO siembras_cosechas ({columnas_sql}) "
        f"VALUES ({marcadores_sql}) "
        f"RETURNING {retorno_sql}"
    )
    fila = db.execute(sentencia, datos).mappings().first()
    db.commit()
    return {_MAP_RESPUESTA[k]: v for k, v in dict(fila or {}).items() if k in _MAP_RESPUESTA}


def listar_siembras(db) -> list:
    query = text(
        """
        SELECT id_siembra AS "ID_Siembra",
               id_lote AS "ID_Lote",
               id_variedad AS "ID_Variedad",
               id_campana AS "ID_Campana",
               fecha_siembra AS "Fecha_Siembra",
               fecha_cosecha AS "Fecha_Cosecha",
               kg_cosechados AS "Kg_Cosechados",
               activo
          FROM siembras_cosechas
         ORDER BY fecha_siembra DESC
        """
    )
    return [dict(fila) for fila in db.execute(query).mappings().all()]


def registrar_cosecha(db, id_siembra: str, fecha_cosecha: date, kg_cosechados: float):
    query = text(
        "SELECT * FROM registrar_cosecha(:p_id_siembra, :p_fecha_cosecha, :p_kg_cosechados)"
    )
    result = db.execute(
        query,
        {
            "p_id_siembra": id_siembra,
            "p_fecha_cosecha": fecha_cosecha,
            "p_kg_cosechados": kg_cosechados,
        },
    ).mappings().first()
    db.commit()
    return result

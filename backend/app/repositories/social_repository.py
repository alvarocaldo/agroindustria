from sqlalchemy import text

from app.schemas.social import EntregaCreate


_MAP_RESPUESTA = {
    "id_entrega": "ID_Entrega",
    "id_programa": "ID_Programa",
    "id_beneficiario": "ID_Beneficiario",
    "raciones": "Raciones",
    "fecha_entrega": "Fecha_Entrega",
}

_COLUMNAS_INSERT = (
    "id_programa",
    "id_beneficiario",
    "raciones",
    "fecha_entrega",
)

_COLUMNAS_RESPUESTA = (
    "id_entrega",
    "id_programa",
    "id_beneficiario",
    "raciones",
    "fecha_entrega",
)


def create_entrega(db, entrega_in: EntregaCreate) -> dict:
    datos = {
        "id_programa": entrega_in.ID_Programa,
        "id_beneficiario": entrega_in.ID_Beneficiario,
        "raciones": entrega_in.Raciones,
        "fecha_entrega": entrega_in.Fecha_Entrega,
    }

    id_entrega = entrega_in.ID_Entrega
    columnas_insert = list(_COLUMNAS_INSERT)
    if id_entrega is not None and str(id_entrega).strip():
        datos["id_entrega"] = str(id_entrega).strip()
        columnas_insert.append("id_entrega")

    columnas_sql = ", ".join(columnas_insert)
    marcadores_sql = ", ".join(f":{columna}" for columna in columnas_insert)
    retorno_sql = ", ".join(_COLUMNAS_RESPUESTA)
    sentencia = text(
        f"INSERT INTO entregas_programa ({columnas_sql}) "
        f"VALUES ({marcadores_sql}) "
        f"RETURNING {retorno_sql}"
    )
    fila = db.execute(sentencia, datos).mappings().first()
    db.commit()
    return {_MAP_RESPUESTA[k]: v for k, v in dict(fila or {}).items() if k in _MAP_RESPUESTA}

from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError


# (tabla, columnas públicas de la entidad, columna ID). La columna activo se usa
# sólo para filtrar listados; no se expone como campo de creación.
ENTIDADES = {
    "lotes": ("lotes", ("id_lote", "id_fundo", "nombre_lote", "hectareas"), "id_lote"),
    "categorias": ("categorias", ("id_categoria", "nombre_categoria"), "id_categoria"),
    "productos": (
        "productos",
        ("id_producto", "nombre_producto", "id_categoria", "precio_unit"),
        "id_producto",
    ),
    "clientes": ("clientes", ("id_cliente", "nombre_cliente", "pais"), "id_cliente"),
    "programas": ("programas", ("id_programa", "nombre_programa"), "id_programa"),
    "beneficiarios": (
        "beneficiarios",
        ("id_beneficiario", "nombre_beneficiario", "tipo_beneficiario"),
        "id_beneficiario",
    ),
}


def _es_columna_inexistente(exc: SQLAlchemyError, nombre: str) -> bool:
    """Detecta un error de PostgreSQL por columna inexistente (SQLSTATE 42703)."""
    orig = getattr(exc, "orig", None)
    if getattr(orig, "pgcode", None) == "42703":
        return nombre in str(orig)
    mensaje = str(exc)
    return f'column "{nombre}"' in mensaje or f"column {nombre}" in mensaje


def listar_activos(db, entidad: str) -> list[dict]:
    """Lista los registros activos de un maestro.

    Algunas instalaciones no tienen columna `activo` en todas las tablas; en ese
    caso se reintenta sin el filtro en lugar de devolver un error 500.
    """
    tabla, campos, _id_column = ENTIDADES[entidad]
    columnas_sql = ", ".join(campos)

    try:
        query = text(f"SELECT {columnas_sql} FROM {tabla} WHERE activo IS TRUE")
        filas = db.execute(query).mappings().all()
    except SQLAlchemyError as exc:
        if not _es_columna_inexistente(exc, "activo"):
            raise
        db.rollback()
        query = text(f"SELECT {columnas_sql} FROM {tabla}")
        filas = db.execute(query).mappings().all()

    return [dict(fila) for fila in filas]


def crear(db, entidad: str, datos: dict) -> dict:
    """Inserta un maestro y recupera el ID generado por el trigger BEFORE INSERT.

    El ID no viaja en `datos`: se omite del INSERT para que PostgreSQL lo
    genere. RETURNING permite responder con el código autogenerado sin depender
    de un `refresh` por clave primaria (que aún no existe en la sesión).
    """
    tabla, campos, id_column = ENTIDADES[entidad]
    desconocidas = [columna for columna in datos if columna not in campos]
    if desconocidas:
        raise SQLAlchemyError(
            f"Columnas no válidas para {entidad}: {', '.join(desconocidas)}"
        )

    columnas_insert = [columna for columna in campos if columna in datos]
    columnas_sql = ", ".join(columnas_insert)
    marcadores_sql = ", ".join(f":{columna}" for columna in columnas_insert)
    retorno_sql = ", ".join(dict.fromkeys([*columnas_insert, id_column]))

    sentencia = text(
        f"INSERT INTO {tabla} ({columnas_sql}) "
        f"VALUES ({marcadores_sql}) "
        f"RETURNING {retorno_sql}"
    )
    fila = db.execute(sentencia, datos).mappings().first()
    db.commit()
    return dict(fila) if fila is not None else {}

from sqlalchemy import text


def login_usuario(db, username: str):
    query = text("SELECT * FROM login_usuario(:username)")
    result = db.execute(query, {"username": username}).mappings().first()
    return result


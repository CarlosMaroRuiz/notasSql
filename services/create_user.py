from core.db.conector import DBConector
def create_user(username: str, email: str) -> None:
    db = DBConector()
    cursor = db.get_cursor()

    try:
        cursor.execute(
            "INSERT INTO usuarios (nombre, email) VALUES (%s, %s);",
            (username, email)
        )
        db.commit()
        print(f"Usuario '{username}' creado exitosamente.")
    except Exception as e:
        db.conn.rollback()
        print(f"Error al crear el usuario: {e}")
    finally:
        cursor.close()
        db.close()
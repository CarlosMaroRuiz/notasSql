from core.db.conector import DBConector
from typing import Optional


def find_id_user(email: str) -> Optional[int]:
    with DBConector() as db:
        cursor = db.get_cursor()

        cursor.execute(
            "SELECT id FROM usuarios WHERE email = %s",
            (email,)
        )
        result = cursor.fetchone()
        cursor.close()

        return result[0] if result else None

from core.db import DBConector
from .find_id_user import find_id_user
def create_acount_user(email: str) -> None:
    #extraer id user
    db = DBConector()
    cursor = db.get_cursor()
   
    user_id = find_id_user(email)
    if not user_id:
        print(f"Usuario con email '{email}' no encontrado.")
        return
    try:
        cursor.execute(
            "INSERT INTO cuentas (usuario_id, numero_cuenta, saldo) VALUES (%s, %s, %s);",
            (user_id, f"ACCT{user_id:06d}", 0.0)
        )
        db.commit()
        print(f"Cuenta para el usuario con email '{email}' creada exitosamente.")

    except Exception as e:
        print(f"Error al crear la cuenta: {e}")
    finally:
        cursor.close()
        db.close()
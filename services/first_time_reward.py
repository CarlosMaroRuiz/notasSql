from core.db import DBConector

def first_time_reward(user_id: int) -> None:
    # Asignar recompensa inicial al usuario
    db = DBConector()
    cursor = db.get_cursor()
    try:
        cursor.execute(
            "UPDATE cuentas SET saldo = saldo + %s WHERE usuario_id = %s;",
            (100.0, user_id)
        )
        db.commit()
        print(f"Recompensa inicial asignada al usuario con ID '{user_id}'.")
    except Exception as e:
        db.conn.rollback()
        print(f"Error al asignar la recompensa inicial: {e}")
    finally:
        cursor.close()
        db.close()
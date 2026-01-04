"""
Que es la atomicidad en bases de datos:
La atomicidad es una de las propiedades 
principales de las transacciones en bases de datos,

Concepto Fundamental
Una transacción es "todo o nada" (all-or-nothing). O se ejecuta completamente, 
o no se ejecuta en absoluto. No hay estados intermedios.


Una transacción es atómica si 
todas sus operaciones se ejecutan completamente o ninguna se ejecuta
--> rollback si falla alguna operacion
"""
from core.db.conector import DBConector
from services import find_id_user
from mysql.connector import Error as MySQLError #--> para errores de mysql

# Ejemplo de uso de atomicidad en una transacción

def transfer_funds(from_user_id: int, to_user_id: int, amount: float) -> None:
    """
    Realiza una transferencia de fondos entre dos usuarios.
    """
    with DBConector() as db:
        cursor = db.get_cursor()
        try:
            # Deduct funds from the sender
            cursor.execute(
                "UPDATE cuentas SET saldo = saldo - %s WHERE usuario_id = %s;",
                (amount, from_user_id)
            )

            # Add funds to the receiver
            cursor.execute(
                "UPDATE cuentas SET saldo = saldo + %s WHERE usuario_id = %s;",
                (amount, to_user_id)
            )

            # Commit the transaction
            db.commit()
            print(f"Transferencia de {amount} de usuario {from_user_id} a usuario {to_user_id} completada exitosamente.")
        except MySQLError as e:
            # Rollback in case of error
            db.conn.rollback()
            print(f"Error en la transferencia:")
            if e.errno == 3819:
                print("Saldo insuficiente para completar la transferencia.")
            else:
                print(f"Detalles del error: {e}")
    
        except Exception as e:
            db.conn.rollback()
            print(f"Error inesperado en la transferencia: {e}")
            print()
        finally:
            cursor.close()


email_from = "user1@example.com"
email_to = "user2@example.com"
amount = 100.0

#extract user ids from emails
id_from = find_id_user(email_from)
id_to = find_id_user(email_to)

if id_from is not None and id_to is not None:
    transfer_funds(id_from, id_to, amount)
else:
    print("Uno de los usuarios no existe.")
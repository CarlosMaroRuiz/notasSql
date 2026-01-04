from core.enviroment import env
from mysql.connector import MySQLConnection, Error
from mysql.connector.cursor import MySQLCursor
from mysql import connector


class DBConector:
    def __init__(self):
        self.conn: MySQLConnection = self.get_connection()

    def get_connection(self) -> MySQLConnection:
        try:
            return connector.connect(
                host=env.MYSQL_HOST,
                user=env.MYSQL_USER,
                password=env.MYSQL_PASSWORD,
                database=env.MYSQL_DATABASE,
                port=env.PORT,
                autocommit=False
            )
        except Error as e:
            raise RuntimeError(f"Error conectando a MySQL: {e}")

    def get_cursor(self) -> MySQLCursor:
        return self.conn.cursor()

    def commit(self):
        self.conn.commit()

    def close(self):
        if self.conn.is_connected():
            self.conn.close()

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        self.close()


"""
Explicaciones:

Que es MySQLConnection:
MySQLConnection es una clase proporcionada por el conector MySQL de Python 
(mysql-connector-python) que representa una conexión activa
a una base de datos MySQL. Esta clase permite interactuar 
con la base de datos, ejecutar consultas
---------------------------------------------------------------------
"""
from core.db.conector import DBConector
from mysql.connector import Error
class Migrations:
    def __init__(self):
        self.db = DBConector()
        self.cursor = self.db.get_cursor()

    def create_tables(self) -> list[tuple[str, str]]:
        return [
            (
                "migrations",
                """
                CREATE TABLE migrations (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    migration_name VARCHAR(255) NOT NULL UNIQUE,
                    executed_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                );
                """
            ),
            (
                "usuarios",
                """
                CREATE TABLE usuarios (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    nombre VARCHAR(100) NOT NULL,
                    email VARCHAR(100) NOT NULL UNIQUE,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                );
                """
            ),
            (
                "cuentas",
                """
                CREATE TABLE cuentas (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    usuario_id INT NOT NULL,
                    numero_cuenta VARCHAR(20) NOT NULL UNIQUE,
                    saldo DECIMAL(15, 2) NOT NULL DEFAULT 0,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (usuario_id) REFERENCES usuarios(id)
                );
                """
            )
        ]


    def exist_tables(self) -> bool:
        self.cursor.execute(
            """
            SELECT COUNT(*)
            FROM information_schema.tables
            WHERE table_schema = DATABASE()
            AND table_name IN ('usuarios', 'cuentas');
            """
        )
        count = self.cursor.fetchone()[0]
        return count == 2

    def run_tables(self):
        try:
            if self.exist_tables():
                print("Las tablas ya existen, no se ejecuta nada")
                return

            print("Creando tablas...")

            for table_name, sql in self.create_tables():
                self.cursor.execute(sql)
                print(f"Tabla creada: {table_name}")

            self.db.commit()
            print("Migraciones ejecutadas correctamente")

        except Error as e:
            self.db.conn.rollback()
            raise RuntimeError(f"Error ejecutando migraciones: {e}")

        finally:
            self.cursor.close()
            self.db.close()


migrations = Migrations()


from dotenv import load_dotenv
import os

load_dotenv()
#centralizar la gestion de las variables de entorno
class Enviromnt:
    MYSQL_HOST = os.getenv("MYSQL_HOST")
    MYSQL_USER = os.getenv("MYSQL_USER")
    MYSQL_PASSWORD = os.getenv("MYSQL_PASSWORD")
    MYSQL_DATABASE = os.getenv("MYSQL_DATABASE")
    PORT = int(os.getenv("PORT", 3306))

#para importacion directa
env = Enviromnt()

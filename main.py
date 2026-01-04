#ejecutaremos por primera las migraciones
from core.db import migrations
from services import create_user, create_acount_user

if __name__ == "__main__":
    #migrations.run_tables()
    #usuarios test
    for i in range(1, 30):
        email = f"user{i}@example.com"
        create_acount_user(email)
       
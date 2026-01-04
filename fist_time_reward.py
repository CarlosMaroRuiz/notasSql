from services.first_time_reward import first_time_reward
from services.find_id_user import find_id_user


if __name__ == "__main__":
    #simular la asignacion de recompensa por primera vez
    for i in range(1, 30):
        email = f"user{i}@example.com"
        user_id = find_id_user(email)
        if user_id:
            first_time_reward(user_id)
        else:
            print(f"Usuario con email '{email}' no encontrado.")
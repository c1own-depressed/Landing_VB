from app.database import SessionLocal
from app.crud import create_user, get_user_by_login

# --- ВАШІ ДАНІ ДЛЯ ВХОДУ ---
ADMIN_LOGIN = "123"
ADMIN_PASSWORD = "123" # <-- ЗАМІНІТЬ ЦЕ НА СВІЙ НАДІЙНИЙ ПАРОЛЬ
ADMIN_ROLE = "admin"
# ---------------------------

db = SessionLocal()

# Перевіряємо, чи користувач вже існує
existing_user = get_user_by_login(db, login=ADMIN_LOGIN)

if existing_user:
    print(f"Користувач з логіном '{ADMIN_LOGIN}' вже існує.")
else:
    # Створюємо нового адміна
    create_user(db=db, login=ADMIN_LOGIN, password=ADMIN_PASSWORD, role=ADMIN_ROLE)
    print(f"Адміністратора '{ADMIN_LOGIN}' успішно створено!")

db.close()
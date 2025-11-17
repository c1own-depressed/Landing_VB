# URL для підключення до бази даних
DATABASE_URL="postgresql+psycopg2://YOUR_USER:YOUR_PASSWORD@localhost:5432/YOUR_DB"

# Секретний ключ для JWT токенів (згенеруйте новий!)
SECRET_KEY="YOUR_SUPER_SECRET_KEY_GOES_HERE"
ALGORITHM="HS256"
ACCESS_TOKEN_EXPIRE_MINUTES=180

# Сюди потрібно вставити вміст вашого JSON ключа від Google
GOOGLE_CREDENTIALS_JSON='PASTE_YOUR_GOOGLE_SERVICE_ACCOUNT_JSON_HERE'

# 🚀 Проект "Vape Brothers Landing"

Це повний стек веб-додатку, що складається з бекенду на Python (FastAPI) та фронтенду на Vue.js.

## 📂 Структура проекту

* `/front`: Фронтенд-додаток (Vue.js, Vite)
* `/back`: Бекенд-сервер (FastAPI, SQLAlchemy, Alembic)

---

## 🏁 Як запустити проект

Вам потрібно буде запустити два термінали: один для бекенду, один для фронтенду.

### 1. ⚙️ Запуск Back-End (Python / FastAPI)

1.  **Перейдіть до теки:**
    ```bash
    cd back
    ```

2.  **Створіть файл `.env`:**
    Скопіюйте файл `back/.env.example` і перейменуйте копію на `back/.env`.
    ```bash
    cp .env.example .env
    ```
    Відкрийте `back/.env` та заповніть його вашими **реальними** даними (пароль до БД, новий Google JSON ключ тощо).

3.  **Створіть та активуйте віртуальне оточення:**
    * Windows:
        ```bash
        python -m venv .venv
        .\.venv\Scripts\activate
        ```
    * macOS/Linux:
        ```bash
        python3 -m venv .venv
        source .venv/bin/activate
        ```

4.  **Встановіть залежності:**
    ```bash
    pip install -r requirements.txt
    ```

5.  **Застосуйте міграції бази даних:**
    (Це створить всі необхідні таблиці у вашій БД)
    ```bash
    alembic upgrade head
    ```

6.  **Запустіть сервер:**
    ```bash
    uvicorn app.main:app --reload
    ```
    Сервер буде доступний за адресою `http://127.0.0.1:8000`.

### 2. 🖥️ Запуск Front-End (Vue.js / Vite)

1.  **Відкрийте НОВИЙ термінал** і перейдіть до теки:
    ```bash
    cd front
    ```

2.  **Встановіть залежності:**
    ```bash
    npm install
    ```

3.  **Запустіть dev-сервер:**
    ```bash
    npm run dev
    ```
    Додаток буде доступний за адресою, яку Vite покаже у терміналі (зазвичай `http://localhost:5173`).

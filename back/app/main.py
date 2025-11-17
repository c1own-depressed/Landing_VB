from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from apscheduler.schedulers.background import BackgroundScheduler
from contextlib import asynccontextmanager
from fastapi.staticfiles import StaticFiles
from .database import engine, SessionLocal
from . import models, crud, schemas
from .routers import posts, auth, locations

from .google_sheets_service import get_locations_from_sheet


def sync_locations_from_google_sheets():
    """
    Запускає синхронізацію: отримує дані з сервісу Google Sheets
    та оновлює їх в базі даних.
    """
    print("Запуск планового завдання синхронізації локацій...")
    db = SessionLocal()
    try:
        locations_data = get_locations_from_sheet()
        if locations_data:
            locations_to_create = [schemas.LocationCreate(**loc) for loc in locations_data]
            crud.update_locations(db, locations=locations_to_create)
            print("Синхронізацію локацій з БД завершено.")
        else:
            print("Не отримано даних з Google Sheets для синхронізації.")
    except Exception as e:
        print(f"ПОМИЛКА під час планової синхронізації з БД: {e}")
    finally:
        db.close()


@asynccontextmanager
async def lifespan(app: FastAPI):
    print("Додаток запускається...")

    sync_locations_from_google_sheets()

    scheduler = BackgroundScheduler(timezone='Europe/Kiev')

    scheduler.add_job(
        sync_locations_from_google_sheets,
        trigger='cron',
        hour=10,
        minute=00
    )

    scheduler.start()
    print("Планувальник запущено. Наступне оновлення о 10:00 (Europe/Kiev).")

    yield

    print("Додаток зупиняється...")
    scheduler.shutdown()


models.Base.metadata.create_all(bind=engine)


app = FastAPI(lifespan=lifespan)


app.mount("/uploads", StaticFiles(directory="uploads"), name="uploads")


origins = [
    "http://localhost",
    "http://localhost:5173",
    # "https://your-domain.com",         #  майбутній домен
    # "https://www.your-domain.com",     #  www-версію
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router)
app.include_router(posts.router)
app.include_router(locations.router)


@app.get("/")
def read_root():
    return {"message": "Welcome to Vape Brothers API"}

from sqlalchemy.orm import Session
from . import models, schemas, security
import os

def get_user_by_login(db: Session, login: str):
    return db.query(models.User).filter(models.User.login == login).first()


def create_user(db: Session, login: str, password: str, role: str):
    hashed_password = security.get_password_hash(password)
    db_user = models.User(login=login, hashed_password=hashed_password, role=role)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user


def create_post(db: Session, post: schemas.PostCreate, photo_path: str):
    db_post = models.Post(**post.dict(), photo_path=photo_path)
    db.add(db_post)
    db.commit()
    db.refresh(db_post)
    return db_post


def get_posts(db: Session, skip: int = 0, limit: int = 100):
    # 💡 Оновлено: сортуємо від найновіших до найстаріших
    return db.query(models.Post).order_by(models.Post.created_at.desc()).offset(skip).limit(limit).all()


def get_post(db: Session, post_id: int):
    """Отримує один пост за його ID."""
    return db.query(models.Post).filter(models.Post.id == post_id).first()


def update_post(db: Session, post_id: int, title: str, text: str, new_photo_path: str = None):
    """
    Оновлює пост. Якщо 'new_photo_path' надано,
    старий файл буде видалено, а шлях оновлено.
    """
    db_post = db.query(models.Post).filter(models.Post.id == post_id).first()
    if not db_post:
        return None

    db_post.title = title
    db_post.text = text

    if new_photo_path:
        old_path = db_post.photo_path
        if old_path and os.path.exists(old_path):
            try:
                os.remove(old_path)
            except OSError as e:
                print(f"Помилка видалення старого файлу {old_path}: {e}")

        db_post.photo_path = new_photo_path

    db.commit()
    db.refresh(db_post)
    return db_post


def delete_post(db: Session, post_id: int):
    db_post = db.query(models.Post).filter(models.Post.id == post_id).first()
    if db_post:
        photo_path = db_post.photo_path
        if photo_path and os.path.exists(photo_path):
            try:
                os.remove(photo_path)
            except OSError as e:
                print(f"Помилка видалення файлу {photo_path}: {e}")

        db.delete(db_post)
        db.commit()
    return db_post


def update_locations(db: Session, locations: list[schemas.LocationCreate]):
    db.query(models.Location).delete()
    for loc_data in locations:
        db_location = models.Location(**loc_data.dict())
        db.add(db_location)
    db.commit()
    print(f"Базу даних оновлено. Додано {len(locations)} локацій.")


def get_locations(db: Session):
    return db.query(models.Location).all()
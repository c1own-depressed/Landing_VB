from fastapi import APIRouter, Depends, HTTPException, UploadFile, File, Form
from sqlalchemy.orm import Session
import shutil
import os
from typing import List, Optional

from .. import crud, models, schemas, security
from ..database import get_db

router = APIRouter(
    prefix="/posts",
    tags=["posts"]
)

UPLOAD_DIR = "uploads"



@router.post("/", response_model=schemas.PostInDB)
def create_post(
        title: str = Form(...),
        text: str = Form(...),
        file: UploadFile = File(...),
        db: Session = Depends(get_db),
        current_admin: models.User = Depends(security.get_current_admin_user)
):
    if not os.path.exists(UPLOAD_DIR):
        os.makedirs(UPLOAD_DIR)

    try:
        file_extension = file.filename.split('.')[-1]
        unique_filename = f"{security.create_random_string(16)}.{file_extension}"
        file_path = os.path.join(UPLOAD_DIR, unique_filename)

        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)
    except Exception as e:
        print(f"Помилка збереження файлу: {e}")
        raise HTTPException(status_code=500, detail="Не вдалося зберегти файл.")
    finally:
        file.file.close()

    post_data = schemas.PostCreate(title=title, text=text)
    return crud.create_post(db=db, post=post_data, photo_path=file_path)


@router.put("/{post_id}", response_model=schemas.PostInDB)
def update_post_endpoint(
        post_id: int,
        title: str = Form(...),
        text: str = Form(...),
        file: Optional[UploadFile] = File(None),  # Файл опційний
        db: Session = Depends(get_db),
        current_admin: models.User = Depends(security.get_current_admin_user)
):
    new_photo_path = None

    if file:
        if not os.path.exists(UPLOAD_DIR):
            os.makedirs(UPLOAD_DIR)
        try:
            file_extension = file.filename.split('.')[-1]
            unique_filename = f"{security.create_random_string(16)}.{file_extension}"
            new_photo_path = os.path.join(UPLOAD_DIR, unique_filename)

            with open(new_photo_path, "wb") as buffer:
                shutil.copyfileobj(file.file, buffer)
        except Exception as e:
            print(f"Помилка збереження нового файлу: {e}")
            raise HTTPException(status_code=500, detail="Не вдалося зберегти новий файл.")
        finally:
            file.file.close()

    db_post = crud.update_post(
        db=db,
        post_id=post_id,
        title=title,
        text=text,
        new_photo_path=new_photo_path
    )

    if db_post is None:
        raise HTTPException(status_code=404, detail="Post not found")
    return db_post


@router.delete("/{post_id}", response_model=schemas.PostInDB)
def delete_post_endpoint(
        post_id: int,
        db: Session = Depends(get_db),
        current_admin: models.User = Depends(security.get_current_admin_user)
):
    db_post = crud.delete_post(db=db, post_id=post_id)
    if db_post is None:
        raise HTTPException(status_code=404, detail="Post not found")
    return db_post


@router.get("/", response_model=List[schemas.PostInDB])
def read_posts(skip: int = 0, limit: int = 10, db: Session = Depends(get_db)):
    posts = crud.get_posts(db, skip=skip, limit=limit)
    return posts


@router.get("/{post_id}", response_model=schemas.PostInDB)
def read_post(post_id: int, db: Session = Depends(get_db)):
    """
    Отримує один пост за ID. Доступно для всіх.
    """
    db_post = crud.get_post(db, post_id=post_id)
    if db_post is None:
        raise HTTPException(status_code=404, detail="Post not found")
    return db_post
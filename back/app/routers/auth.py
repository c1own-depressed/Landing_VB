from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session

# 💡 ОСЬ ВИПРАВЛЕННЯ: Я додав 'models' в цей рядок
from .. import crud, schemas, security, models
from ..database import get_db

router = APIRouter(tags=["auth"])

@router.post("/login", response_model=schemas.Token)
def login_for_access_token(db: Session = Depends(get_db), form_data: OAuth2PasswordRequestForm = Depends()):
    user = crud.get_user_by_login(db, login=form_data.username)
    if not user or not security.verify_password(form_data.password, user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    access_token = security.create_access_token(data={"sub": user.login, "role": user.role})
    return {"access_token": access_token, "token_type": "bearer"}

@router.get("/check-admin")
def check_admin_status(
    current_admin: models.User = Depends(security.get_current_admin_user)
):
    """
    Простий ендпоінт для перевірки, чи є поточний
    користувач адміном.
    """
    return {"is_admin": True}
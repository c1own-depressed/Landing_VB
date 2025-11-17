from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List

from .. import crud, schemas
from ..database import get_db

router = APIRouter(prefix="/locations", tags=["locations"])

@router.get("/", response_model=List[schemas.LocationInDB])
def read_locations(db: Session = Depends(get_db)):
    """
    Ендпоінт для отримання списку всіх локацій з бази даних.
    """
    locations = crud.get_locations(db)
    return locations
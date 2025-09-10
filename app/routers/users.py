from app import schemas
from app.core.auth_handler import auth_handler
from app.crud import user as crud_user
from app.db.session import get_db
from app.models.user import User
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

router = APIRouter(prefix="/users", tags=["users"])

@router.post("/", response_model=schemas.UserOut, status_code=201)
def create_user(user_in: schemas.UserCreate, db: Session = Depends(get_db)):
    existing = crud_user.get_user_by_username(db, user_in.username)
    if existing:
        raise HTTPException(status_code=400, detail="username already exists")
    return crud_user.create_user(db, user_in)

@router.get("/me", response_model=schemas.UserOut)
def get_logged_in_user(current_user: User = Depends(auth_handler.get_current_user)):
    return current_user

@router.get("/{user_id}", response_model=schemas.UserOut)
def get_user(user_id: int, db: Session = Depends(get_db)):
    user = crud_user.get_user(db, user_id)
    if not user:
        raise HTTPException(status_code=404, detail="user not found")
    return user

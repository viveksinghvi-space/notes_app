import app.schemas as schemas
from app.core.auth_handler import auth_handler
from app.models.user import User
from sqlalchemy.orm import Session


def create_user(db: Session, user_in: schemas.UserCreate):
    hashed = auth_handler.get_password_hash(user_in.password)
    db_user = User(username=user_in.username, hashed_password=hashed)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

def get_user(db: Session, user_id: int):
    return db.query(User).filter(User.id == user_id).first()

def get_user_by_username(db: Session, username: str):
    return db.query(User).filter(User.username == username).first()



def authenticate_user(db: Session, username: str, password: str):
    user = get_user_by_username(db, username)
    if not user:
        return None
    if not auth_handler.verify_password(password, user.hashed_password): # type: ignore
        return None
    return user
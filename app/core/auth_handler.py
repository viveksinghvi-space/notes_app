from datetime import UTC, datetime, timedelta

from app.auth.auth_config import auth_config
from app.auth.auth_exceptions import InvalidToken, TokenExpired
from app.db.session import get_db
from app.models.user import User
from fastapi import Depends, Security
from fastapi.security import OAuth2PasswordBearer
from jose import ExpiredSignatureError, JWTError, jwt
from passlib.context import CryptContext
from sqlalchemy.orm import Session


class AuthHandler:
    oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")
    pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

    # password hashing
    def get_password_hash(self, password: str):
        return self.pwd_context.hash(password)

    def verify_password(self, plain_pwd: str, hashed_pwd: str):
        return self.pwd_context.verify(plain_pwd, hashed_pwd)

    # create token
    def encode_token(self, username: str) -> str:
        issued_at = datetime.now(UTC)
        expires_at = issued_at + timedelta(minutes=auth_config.ACCESS_TOKEN_EXP_IN_MIN)
        payload = {
            "iat": issued_at,
            "exp": expires_at,
            "sub": username,
        }
        return jwt.encode(
            payload, auth_config.JWT_SECRET, algorithm=auth_config.JWT_ALG
        )

    # decode token
    def decode_token(self, token: str):
        try:
            payload = jwt.decode(
                token,
                key=auth_config.JWT_SECRET,
                algorithms=[auth_config.JWT_ALG],
            )
            return payload.get("sub")  # username
        except ExpiredSignatureError:
            raise TokenExpired()
        except JWTError:
            raise InvalidToken()

    # wrapper used by FastAPI routes
    def auth_wrapper(self, token: str = Security(oauth2_scheme)):
        return self.decode_token(token)

    # Get current user object from DB
    def get_current_user(
        self, db: Session = Depends(get_db), token: str = Security(oauth2_scheme)
    ) -> User:
        username = self.decode_token(token)
        if username is None:
            raise InvalidToken()
        user = db.query(User).filter(User.username == username).first()
        if not user:
            raise InvalidToken()
        return user


auth_handler = AuthHandler()

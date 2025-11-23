from fastapi.security import OAuth2PasswordBearer
from datetime import datetime, timedelta
from typing import Optional
from jose import jwt, JWTError
from passlib.context import CryptContext
from fastapi import Depends, HTTPException, status
from sqlalchemy.orm import Session
from models.user import User
from database import get_db
import os
from dotenv import load_dotenv
from utils.password import verify_password, get_password_hash

load_dotenv()

SECRET_KEY = os.getenv("SECRET_KEY")
ALGORITHM = os.getenv("ALGORITHM", "HS256")
ACCESS_TOKEN_EXPIRE_MINUTES = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", 60))

def authenticate_user(db: Session, phone: str, password: str) -> Optional[User]:
    user = db.query(User).filter(User.user_phone == phone).first()
    if not user:
        return None
    if not verify_password(password, user.user_hash):
        return None
    if user.user_role == "guest":
        raise HTTPException(status_code=403, detail="Аккаунт не активирован")
    return user

def create_access_token(data: dict, expires_delta: Optional[timedelta] = None):
    to_encode = data.copy()
    expire = datetime.utcnow() + (expires_delta or timedelta(minutes=15))
    to_encode.update({"exp": expire})
    return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)

def get_current_user(
    token: str = Depends(OAuth2PasswordBearer(tokenUrl="/auth/login")),
    db: Session = Depends(get_db)
):
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        phone: str = payload.get("sub")
        role: str = payload.get("role")
        if phone is None or role is None:
            raise credentials_exception
        # Проверим, что пользователь всё ещё активен (опционально)
        user = db.query(User).filter(User.user_phone == phone).first()
        if not user or user.user_role != role:
            raise credentials_exception
        return user
    except JWTError:
        raise credentials_exception

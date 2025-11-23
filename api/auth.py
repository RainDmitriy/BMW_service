from datetime import timedelta
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from schemas.auth import RegisterRequest, LoginRequest, Token
from security.auth import authenticate_user, create_access_token
from utils.password import get_password_hash
from database import get_db
from models.user import User
from models.db_models import Employee

router = APIRouter(prefix="/auth", tags=["auth"])

@router.post("/register", status_code=status.HTTP_201_CREATED)
def register(req: RegisterRequest, db: Session = Depends(get_db)):
    existing = db.query(User).filter(User.user_phone == req.phone).first()
    if existing:
        raise HTTPException(status_code=400, detail="Телефон уже зарегестрирован, обратитесь к администратору БД для уточнения подробностей")

    employee = db.query(Employee).filter(
        Employee.phone == req.phone
    ).first()
    if not employee:
        raise HTTPException(400, "Сотрудник с таким телефоном не найден")


    hashed = get_password_hash(req.password)
    new_user = User(
        user_phone=req.phone,
        user_role="guest",  # ← ОБЯЗАТЕЛЬНО guest
        user_hash=hashed
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return {"message": "Пользователь зарегестрирован. Ожидается активация роли АИБом."}

@router.post("/login", response_model=Token)
def login(req: LoginRequest, db: Session = Depends(get_db)):
    user = authenticate_user(db, req.phone, req.password)
    if not user:
        raise HTTPException(status_code=401, detail="Неверный логин или пароль. Возможно, аккаунт не активирован")
    access_token = create_access_token(
        data={"sub": user.user_phone, "role": user.user_role},
        expires_delta=timedelta(minutes=60)
    )
    return {
        "access_token": access_token,
        "token_type": "bearer",
        "role": user.user_role
    }

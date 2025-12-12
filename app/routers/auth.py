# app/routers/auth.py

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from fastapi.security import OAuth2PasswordRequestForm
from app.database import get_db
from app.models import User  # Import User model from models.py
from app.schemas import RegisterSchema, LoginResponse  # Import schemas from schemas.py
from app.core.jwt_handler import create_access_token
#from app.utils import hash_password, verify_password

router = APIRouter(
    prefix="/auth",
    tags=["Authentication"]
)


# ------------------------
# REGISTER USER
# ------------------------
@router.post("/register", summary="Register a new user")
def register_user(payload: RegisterSchema, db: Session = Depends(get_db)):
    # Check if email already exists
    user_exist = db.query(User).filter(User.email == payload.email).first()
    if user_exist:
        raise HTTPException(status_code=400, detail="Email already registered")

    new_user = User(
        name=payload.name,
        email=payload.email,
        password=hash_password(payload.password),
        role=payload.role,
        batch=payload.batch
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return {"message": "User registered successfully"}


# ------------------------
# LOGIN USER
# ------------------------
@router.post("/login", response_model=LoginResponse, summary="Login and get access token")
def login_user(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    # Authenticate user by email
    user = db.query(User).filter(User.email == form_data.username).first()

    if not user or not verify_password(form_data.password, user.password):
        raise HTTPException(status_code=401, detail="Invalid email or password")

    # Create JWT token
    token = create_access_token({
        "id": user.id,
        "email": user.email,
        "role": user.role
    })

    return {
        "access_token": token,
        "token_type": "bearer"
    }

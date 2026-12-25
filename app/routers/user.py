from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
import bcrypt

from app.database import get_db
from app.schemas.user import UserCreate, UserOut
from app.crud import user as crud_user

router = APIRouter(
    prefix="/users",
    tags=["Users"]
)



@router.post("/register", response_model=UserOut)
def register(user: UserCreate, db: Session = Depends(get_db)):

    db_user = crud_user.get_user_by_email(db, user.email)

    if db_user:
        raise HTTPException(
            status_code=400,
            detail="Email already registered"
        )

    password_hash = bcrypt.hashpw(
        user.password.encode("utf-8"),
        bcrypt.gensalt()
    ).decode("utf-8")

    return crud_user.create_user(
        db,
        email=user.email,
        password_hash=password_hash
    )


@router.post("/login")
def login(user: UserCreate, db: Session = Depends(get_db)):

    db_user = crud_user.get_user_by_email(db, user.email)

    if not db_user:
        raise HTTPException(
            status_code=401,
            detail="Incorrect email or password"
        )

    password_valid = bcrypt.checkpw(
        user.password.encode("utf-8"),
        db_user.password_hash.encode("utf-8")
    )

    if not password_valid:
        raise HTTPException(
            status_code=401,
            detail="Incorrect email or password"
        )

    return {
        "message": "Login successful",
        "user_id": db_user.id
    }

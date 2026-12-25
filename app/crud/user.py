from sqlalchemy.orm import Session

from app.models.user import User

def create_user(db: Session, email: str, password_hash: str):

    db_user = User(
        email=email,
        password_hash=password_hash
    )

    db.add(db_user)
    db.commit()
    db.refresh(db_user)

    return db_user


def get_user(db: Session, user_id: int):

    return db.query(User).filter(User.id == user_id).first()


def get_user_by_email(db: Session, email: str):

    return db.query(User).filter(User.email == email).first()

def delete_user(db: Session, user_id: int):

    db_user = get_user(db, user_id)

    if db_user:
        db.delete(db_user)
        db.commit()

    return db_user

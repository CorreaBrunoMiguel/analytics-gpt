from sqlalchemy.orm import Session
from datetime import datetime

from app.models import User
from app.security import verify_password, hash_password

def create_user(db: Session, name: str, email: str, password: str):
    user = User(
        name=name,
        email=email,
        hashed_password=hash_password(password),
        created_at=datetime.utcnow()
    )

    db.add(user)
    db.commit()
    db.refresh(user)
    return user

def authenticate_user(db: Session, email: str, password: str):
    user = db.query(User).filter(User.email == email).first()
    if not user:
        return None
    if not verify_password(password, user.hashed_password):
        return None
    return user
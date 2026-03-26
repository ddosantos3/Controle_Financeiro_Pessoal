from sqlalchemy.orm import Session

from app.core.config import get_settings
from app.core.security import hash_password, verify_password
from app.models.user import User


def get_user_by_email(db: Session, email: str) -> User | None:
    return db.query(User).filter(User.email == email).first()


def get_user_by_id(db: Session, user_id: str) -> User | None:
    return db.query(User).filter(User.id == user_id).first()


def create_user(db: Session, name: str, email: str, password_hash: str) -> User:
    user = User(name=name, email=email, password_hash=password_hash)
    db.add(user)
    db.commit()
    db.refresh(user)
    return user


def ensure_demo_user(db: Session) -> User:
    settings = get_settings()
    existing = get_user_by_email(db, settings.demo_user_email)
    if existing:
        updated = False
        if existing.name != settings.demo_user_name:
            existing.name = settings.demo_user_name
            updated = True
        if settings.demo_user_password and not verify_password(settings.demo_user_password, existing.password_hash):
            existing.password_hash = hash_password(settings.demo_user_password)
            updated = True
        if updated:
            db.commit()
            db.refresh(existing)
        return existing
    user = User(
        name=settings.demo_user_name,
        email=settings.demo_user_email,
        password_hash=hash_password(settings.demo_user_password),
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    return user

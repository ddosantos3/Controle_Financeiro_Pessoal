from sqlalchemy.orm import Session

from app.core.config import get_settings
from app.core.errors import conflict, unauthorized
from app.core.security import create_access_token, hash_password, verify_password
from app.repositories.user_repo import create_user, ensure_demo_user, get_user_by_email


def register_user(db: Session, name: str, email: str, password: str):
    existing = get_user_by_email(db, email)
    if existing:
        raise conflict("Email already registered")
    password_hash = hash_password(password)
    return create_user(db, name=name, email=email, password_hash=password_hash)


def authenticate_user(db: Session, email: str, password: str) -> str:
    settings = get_settings()
    if settings.env == "local" and email == settings.demo_user_email and password == settings.demo_user_password:
        user = ensure_demo_user(db)
    else:
        user = get_user_by_email(db, email)
    if not user or not verify_password(password, user.password_hash):
        raise unauthorized("Invalid credentials")
    return create_access_token(subject=user.id)

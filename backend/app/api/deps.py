from fastapi import Depends, Header
from sqlalchemy.orm import Session

from app.core.config import get_settings
from app.core.errors import unauthorized
from app.core.security import decode_access_token
from app.db.session import get_db
from app.repositories.user_repo import ensure_demo_user, get_user_by_id


def get_current_user(
    db: Session = Depends(get_db),
    authorization: str | None = Header(default=None),
):
    settings = get_settings()
    if not settings.auth_required:
        return ensure_demo_user(db)

    if not authorization or not authorization.startswith("Bearer "):
        raise unauthorized("Missing token")

    token = authorization.replace("Bearer ", "").strip()
    try:
        payload = decode_access_token(token)
    except ValueError:
        raise unauthorized("Invalid token")
    user_id = payload.get("sub")
    if not user_id:
        raise unauthorized("Invalid token")

    user = get_user_by_id(db, user_id)
    if not user:
        raise unauthorized("User not found")
    return user

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.api.deps import get_current_user
from app.core.errors import not_found
from app.db.session import get_db
from app.models.category import CategoryType
from app.schemas.category import CategoryCreate, CategoryOut, CategoryUpdate
from app.repositories.category_repo import (
    create_category,
    delete_category,
    get_category,
    list_categories,
    update_category,
)

router = APIRouter()


@router.get("/", response_model=list[CategoryOut])
def list_all(
    category_type: CategoryType | None = None,
    db: Session = Depends(get_db),
    user=Depends(get_current_user),
):
    return list_categories(db, user_id=user.id, category_type=category_type)


@router.post("/", response_model=CategoryOut)
def create(payload: CategoryCreate, db: Session = Depends(get_db), user=Depends(get_current_user)):
    return create_category(
        db,
        user_id=user.id,
        name=payload.name,
        category_type=payload.type,
        color=payload.color,
    )


@router.put("/{category_id}", response_model=CategoryOut)
def update(
    category_id: str,
    payload: CategoryUpdate,
    db: Session = Depends(get_db),
    user=Depends(get_current_user),
):
    category = get_category(db, user_id=user.id, category_id=category_id)
    if not category:
        raise not_found("Category")
    return update_category(db, category, payload.model_dump(exclude_unset=True))


@router.delete("/{category_id}")
def remove(category_id: str, db: Session = Depends(get_db), user=Depends(get_current_user)):
    category = get_category(db, user_id=user.id, category_id=category_id)
    if not category:
        raise not_found("Category")
    delete_category(db, category)
    return {"status": "deleted"}

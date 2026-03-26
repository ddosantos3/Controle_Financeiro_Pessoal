from typing import Optional

from sqlalchemy.orm import Session

from app.models.category import Category, CategoryType


def list_categories(db: Session, user_id: str, category_type: Optional[CategoryType] = None):
    query = db.query(Category).filter(Category.user_id == user_id)
    if category_type:
        query = query.filter(Category.type == category_type)
    return query.order_by(Category.name.asc()).all()


def get_category(db: Session, user_id: str, category_id: str) -> Category | None:
    return db.query(Category).filter(Category.user_id == user_id, Category.id == category_id).first()


def create_category(db: Session, user_id: str, name: str, category_type: CategoryType, color: str | None):
    category = Category(user_id=user_id, name=name, type=category_type, color=color)
    db.add(category)
    db.commit()
    db.refresh(category)
    return category


def update_category(db: Session, category: Category, payload: dict):
    for key, value in payload.items():
        setattr(category, key, value)
    db.commit()
    db.refresh(category)
    return category


def delete_category(db: Session, category: Category) -> None:
    db.delete(category)
    db.commit()

from datetime import date
from typing import Optional

from sqlalchemy.orm import Session

from app.models.entry import EntryStatus, EntryType, FinancialEntry, FixedType


def list_entries(
    db: Session,
    user_id: str,
    start_date: Optional[date] = None,
    end_date: Optional[date] = None,
    status: Optional[EntryStatus] = None,
    entry_type: Optional[EntryType] = None,
    fixed_or_variable: Optional[FixedType] = None,
    category_id: Optional[str] = None,
):
    query = db.query(FinancialEntry).filter(FinancialEntry.user_id == user_id)
    if start_date:
        query = query.filter(FinancialEntry.competence_date >= start_date)
    if end_date:
        query = query.filter(FinancialEntry.competence_date <= end_date)
    if status:
        query = query.filter(FinancialEntry.status == status)
    if entry_type:
        query = query.filter(FinancialEntry.entry_type == entry_type)
    if fixed_or_variable:
        query = query.filter(FinancialEntry.fixed_or_variable == fixed_or_variable)
    if category_id:
        query = query.filter(FinancialEntry.category_id == category_id)
    return query.order_by(FinancialEntry.competence_date.desc()).all()


def get_entry(db: Session, user_id: str, entry_id: str) -> FinancialEntry | None:
    return db.query(FinancialEntry).filter(FinancialEntry.user_id == user_id, FinancialEntry.id == entry_id).first()


def create_entry(db: Session, user_id: str, payload: dict):
    entry = FinancialEntry(user_id=user_id, **payload)
    db.add(entry)
    db.commit()
    db.refresh(entry)
    return entry


def update_entry(db: Session, entry: FinancialEntry, payload: dict):
    for key, value in payload.items():
        setattr(entry, key, value)
    db.commit()
    db.refresh(entry)
    return entry


def delete_entry(db: Session, entry: FinancialEntry) -> None:
    db.delete(entry)
    db.commit()

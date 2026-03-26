from datetime import date

from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from app.api.deps import get_current_user
from app.core.errors import not_found
from app.db.session import get_db
from app.models.entry import EntryStatus, EntryType, FixedType
from app.repositories.entry_repo import (
    create_entry,
    delete_entry,
    get_entry,
    list_entries,
    update_entry,
)
from app.schemas.entry import EntryCreate, EntryOut, EntryUpdate
from app.services.entry_service import validate_entry_payload

router = APIRouter()


@router.get("/", response_model=list[EntryOut])
def list_all(
    start_date: date | None = None,
    end_date: date | None = None,
    status: EntryStatus | None = None,
    entry_type: EntryType | None = None,
    fixed_or_variable: FixedType | None = None,
    category_id: str | None = None,
    db: Session = Depends(get_db),
    user=Depends(get_current_user),
):
    return list_entries(
        db,
        user_id=user.id,
        start_date=start_date,
        end_date=end_date,
        status=status,
        entry_type=entry_type,
        fixed_or_variable=fixed_or_variable,
        category_id=category_id,
    )


@router.get("/recent", response_model=list[EntryOut])
def recent_entries(
    limit: int = Query(default=5, ge=1, le=50),
    db: Session = Depends(get_db),
    user=Depends(get_current_user),
):
    entries = list_entries(db, user_id=user.id)
    return entries[:limit]


@router.post("/", response_model=EntryOut)
def create(payload: EntryCreate, db: Session = Depends(get_db), user=Depends(get_current_user)):
    payload_dict = payload.model_dump()
    validate_entry_payload(payload_dict)
    return create_entry(db, user_id=user.id, payload=payload_dict)


@router.put("/{entry_id}", response_model=EntryOut)
def update(
    entry_id: str,
    payload: EntryUpdate,
    db: Session = Depends(get_db),
    user=Depends(get_current_user),
):
    entry = get_entry(db, user_id=user.id, entry_id=entry_id)
    if not entry:
        raise not_found("Entry")
    payload_dict = payload.model_dump(exclude_unset=True)
    if payload_dict:
        current_payload = {
            "entry_type": entry.entry_type,
            "status": entry.status,
            "due_date": entry.due_date,
            "settled_date": entry.settled_date,
        }
        validate_entry_payload({**current_payload, **payload_dict})
    return update_entry(db, entry, payload_dict)


@router.delete("/{entry_id}")
def remove(entry_id: str, db: Session = Depends(get_db), user=Depends(get_current_user)):
    entry = get_entry(db, user_id=user.id, entry_id=entry_id)
    if not entry:
        raise not_found("Entry")
    delete_entry(db, entry)
    return {"status": "deleted"}

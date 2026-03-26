from datetime import date
from typing import Optional

from pydantic import BaseModel, Field

from app.models.entry import EntryStatus, EntryType, FixedType


class EntryBase(BaseModel):
    description: str = Field(min_length=2, max_length=180)
    amount: float = Field(gt=0)
    entry_type: EntryType
    category_id: Optional[str] = None
    sub_type: Optional[str] = Field(default=None, max_length=120)
    fixed_or_variable: FixedType
    status: EntryStatus
    competence_date: date
    due_date: Optional[date] = None
    settled_date: Optional[date] = None
    notes: Optional[str] = Field(default=None, max_length=255)


class EntryCreate(EntryBase):
    pass


class EntryUpdate(BaseModel):
    description: Optional[str] = Field(default=None, min_length=2, max_length=180)
    amount: Optional[float] = Field(default=None, gt=0)
    entry_type: Optional[EntryType] = None
    category_id: Optional[str] = None
    sub_type: Optional[str] = Field(default=None, max_length=120)
    fixed_or_variable: Optional[FixedType] = None
    status: Optional[EntryStatus] = None
    competence_date: Optional[date] = None
    due_date: Optional[date] = None
    settled_date: Optional[date] = None
    notes: Optional[str] = Field(default=None, max_length=255)


class EntryOut(EntryBase):
    id: str

    class Config:
        from_attributes = True

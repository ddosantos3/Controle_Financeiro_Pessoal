from datetime import date, datetime
from enum import Enum
from uuid import uuid4

from sqlalchemy import Date, DateTime, Enum as SqlEnum, ForeignKey, Numeric, String, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base


class EntryType(str, Enum):
    INCOME = "income"
    EXPENSE = "expense"
    PAYABLE = "payable"
    RECEIVABLE = "receivable"


class EntryStatus(str, Enum):
    PENDING = "pending"
    PAID = "paid"
    RECEIVED = "received"
    OVERDUE = "overdue"


class FixedType(str, Enum):
    FIXED = "fixed"
    VARIABLE = "variable"


class FinancialEntry(Base):
    __tablename__ = "financial_entries"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid4()))
    user_id: Mapped[str] = mapped_column(String(36), ForeignKey("users.id"), index=True)
    description: Mapped[str] = mapped_column(String(180), nullable=False)
    amount: Mapped[float] = mapped_column(Numeric(12, 2), nullable=False)
    entry_type: Mapped[EntryType] = mapped_column(SqlEnum(EntryType), nullable=False)
    category_id: Mapped[str] = mapped_column(String(36), ForeignKey("categories.id"), nullable=True)
    sub_type: Mapped[str] = mapped_column(String(120), nullable=True)
    fixed_or_variable: Mapped[FixedType] = mapped_column(SqlEnum(FixedType), nullable=False)
    status: Mapped[EntryStatus] = mapped_column(SqlEnum(EntryStatus), nullable=False)
    competence_date: Mapped[date] = mapped_column(Date, nullable=False)
    due_date: Mapped[date | None] = mapped_column(Date, nullable=True)
    settled_date: Mapped[date | None] = mapped_column(Date, nullable=True)
    notes: Mapped[str | None] = mapped_column(String(255), nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), onupdate=func.now()
    )

    user = relationship("User", backref="entries")
    category = relationship("Category", backref="entries")

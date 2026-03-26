from app.core.errors import AppError
from app.models.entry import EntryStatus, EntryType


def validate_entry_payload(payload: dict) -> None:
    entry_type = payload.get("entry_type")
    status = payload.get("status")
    due_date = payload.get("due_date")
    settled_date = payload.get("settled_date")

    if entry_type in {EntryType.PAYABLE, EntryType.RECEIVABLE} and due_date is None:
        raise AppError(status_code=422, code="validation_error", detail="due_date is required for payables/receivables")

    if settled_date is not None and status not in {EntryStatus.PAID, EntryStatus.RECEIVED}:
        raise AppError(
            status_code=422,
            code="validation_error",
            detail="settled_date requires status paid/received",
        )

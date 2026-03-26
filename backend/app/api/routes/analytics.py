from datetime import date

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.api.deps import get_current_user
from app.db.session import get_db
from app.models.entry import EntryStatus, EntryType, FixedType
from app.repositories.category_repo import list_categories
from app.repositories.entry_repo import list_entries
from app.repositories.goal_repo import list_goals
from app.schemas.analytics import DashboardResponse, Overview
from app.services.analytics_service import (
    compute_alerts,
    compute_category_breakdown,
    compute_insights,
    compute_overview,
    compute_series,
)

router = APIRouter()


def _load_data(
    db: Session,
    user_id: str,
    start_date: date | None,
    end_date: date | None,
    status: EntryStatus | None,
    entry_type: EntryType | None,
    fixed_or_variable: FixedType | None,
    category_id: str | None,
):
    entries = list_entries(
        db,
        user_id=user_id,
        start_date=start_date,
        end_date=end_date,
        status=status,
        entry_type=entry_type,
        fixed_or_variable=fixed_or_variable,
        category_id=category_id,
    )
    categories = list_categories(db, user_id=user_id)
    goals = list_goals(db, user_id=user_id)
    return entries, categories, goals


@router.get("/analytics/overview", response_model=Overview)
def overview(
    start_date: date | None = None,
    end_date: date | None = None,
    status: EntryStatus | None = None,
    entry_type: EntryType | None = None,
    fixed_or_variable: FixedType | None = None,
    category_id: str | None = None,
    db: Session = Depends(get_db),
    user=Depends(get_current_user),
):
    entries, categories, goals = _load_data(
        db,
        user.id,
        start_date,
        end_date,
        status,
        entry_type,
        fixed_or_variable,
        category_id,
    )
    overview_data = compute_overview(entries, goals, categories)
    totals = overview_data["totals"]
    return Overview(
        total_income=totals["income"],
        total_expense=totals["expense"],
        total_payable=totals["payable"],
        total_receivable=totals["receivable"],
        balance=overview_data["balance"],
        savings_progress=overview_data["savings_progress"],
        top_category=overview_data["top_category"],
        health_status=overview_data["health_status"],
    )


@router.get("/dashboard", response_model=DashboardResponse)
def dashboard(
    start_date: date | None = None,
    end_date: date | None = None,
    status: EntryStatus | None = None,
    entry_type: EntryType | None = None,
    fixed_or_variable: FixedType | None = None,
    category_id: str | None = None,
    db: Session = Depends(get_db),
    user=Depends(get_current_user),
):
    entries, categories, goals = _load_data(
        db,
        user.id,
        start_date,
        end_date,
        status,
        entry_type,
        fixed_or_variable,
        category_id,
    )
    overview_data = compute_overview(entries, goals, categories)
    totals = overview_data["totals"]
    overview = Overview(
        total_income=totals["income"],
        total_expense=totals["expense"],
        total_payable=totals["payable"],
        total_receivable=totals["receivable"],
        balance=overview_data["balance"],
        savings_progress=overview_data["savings_progress"],
        top_category=overview_data["top_category"],
        health_status=overview_data["health_status"],
    )

    series = compute_series(entries)
    categories_breakdown = compute_category_breakdown(overview_data["category_totals"], categories)
    insights = compute_insights(overview_data, entries)
    alerts = compute_alerts(entries)

    recent_entries = [
        {
            "id": entry.id,
            "description": entry.description,
            "amount": float(entry.amount),
            "entry_type": entry.entry_type.value,
            "category": entry.category.name if entry.category else None,
            "competence_date": entry.competence_date.isoformat(),
            "status": entry.status.value,
        }
        for entry in entries[:6]
    ]

    goals_payload = [
        {
            "id": goal.id,
            "title": goal.title,
            "target_amount": float(goal.target_amount),
            "current_amount": float(goal.current_amount),
            "status": goal.status.value,
        }
        for goal in goals
    ]

    return DashboardResponse(
        overview=overview,
        series=series,
        categories=categories_breakdown,
        fixed_variable={
            "fixed": overview_data["fixed_total"],
            "variable": overview_data["variable_total"],
        },
        recent_entries=recent_entries,
        goals=goals_payload,
        insights=insights,
        alerts=alerts,
    )

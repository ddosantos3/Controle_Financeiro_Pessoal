from collections import defaultdict
from datetime import date, timedelta
from typing import Iterable, List

from app.models.category import Category
from app.models.entry import EntryStatus, EntryType, FinancialEntry, FixedType
from app.models.goal import Goal


def _to_float(value) -> float:
    try:
        return float(value)
    except (TypeError, ValueError):
        return 0.0


def compute_overview(entries: Iterable[FinancialEntry], goals: Iterable[Goal], categories: Iterable[Category]):
    totals = {"income": 0.0, "expense": 0.0, "payable": 0.0, "receivable": 0.0}
    fixed_total = 0.0
    variable_total = 0.0
    category_totals = defaultdict(float)

    categories_by_id = {category.id: category for category in categories}

    for entry in entries:
        amount = _to_float(entry.amount)
        if entry.entry_type == EntryType.INCOME:
            totals["income"] += amount
        elif entry.entry_type == EntryType.EXPENSE:
            totals["expense"] += amount
        elif entry.entry_type == EntryType.PAYABLE:
            totals["payable"] += amount
        elif entry.entry_type == EntryType.RECEIVABLE:
            totals["receivable"] += amount

        if entry.entry_type in {EntryType.EXPENSE, EntryType.PAYABLE}:
            if entry.fixed_or_variable == FixedType.FIXED:
                fixed_total += amount
            else:
                variable_total += amount
            if entry.category_id:
                category_totals[entry.category_id] += amount

    inflow = totals["income"] + totals["receivable"]
    outflow = totals["expense"] + totals["payable"]
    balance = inflow - outflow

    top_category_name = None
    if category_totals:
        top_id = max(category_totals, key=category_totals.get)
        top_category_name = categories_by_id.get(top_id).name if top_id in categories_by_id else None

    savings_progress = 0.0
    total_target = sum(_to_float(goal.target_amount) for goal in goals)
    total_current = sum(_to_float(goal.current_amount) for goal in goals)
    if total_target > 0:
        savings_progress = min(total_current / total_target, 1.0)

    health_status = "em_risco"
    if inflow > 0:
        ratio = outflow / inflow
        if ratio <= 0.7:
            health_status = "boa"
        elif ratio <= 0.9:
            health_status = "moderada"
        else:
            health_status = "em_risco"

    return {
        "totals": totals,
        "balance": balance,
        "savings_progress": savings_progress,
        "top_category": top_category_name,
        "health_status": health_status,
        "fixed_total": fixed_total,
        "variable_total": variable_total,
        "category_totals": category_totals,
    }


def compute_series(entries: Iterable[FinancialEntry]):
    month_labels = ["Jan", "Fev", "Mar", "Abr", "Mai", "Jun", "Jul", "Ago", "Set", "Out", "Nov", "Dez"]
    series_map = defaultdict(lambda: {"income": 0.0, "expense": 0.0})
    for entry in entries:
        key = entry.competence_date.replace(day=1)
        amount = _to_float(entry.amount)
        if entry.entry_type in {EntryType.INCOME, EntryType.RECEIVABLE}:
            series_map[key]["income"] += amount
        if entry.entry_type in {EntryType.EXPENSE, EntryType.PAYABLE}:
            series_map[key]["expense"] += amount

    ordered_keys = sorted(series_map.keys())
    return [
        {
            "label": month_labels[key.month - 1],
            "income": series_map[key]["income"],
            "expense": series_map[key]["expense"],
        }
        for key in ordered_keys
    ]


def compute_category_breakdown(category_totals: dict, categories: Iterable[Category]):
    categories_by_id = {category.id: category for category in categories}
    breakdown = []
    for category_id, value in category_totals.items():
        category = categories_by_id.get(category_id)
        if category:
            breakdown.append({"name": category.name, "value": value, "color": category.color})
    return sorted(breakdown, key=lambda item: item["value"], reverse=True)


def compute_insights(overview: dict, entries: Iterable[FinancialEntry]):
    insights = []
    totals = overview["totals"]
    inflow = totals["income"] + totals["receivable"]
    outflow = totals["expense"] + totals["payable"]
    fixed_total = overview["fixed_total"]
    category_totals = overview["category_totals"]

    if inflow > 0 and outflow > inflow:
        insights.append(
            {
                "type": "warning",
                "title": "Gastos acima da renda",
                "detail": "As saidas superaram as entradas no periodo.",
            }
        )
    if inflow > 0 and fixed_total / inflow > 0.6:
        insights.append(
            {
                "type": "warning",
                "title": "Despesas fixas elevadas",
                "detail": "Mais de 60% da renda esta comprometida com despesas fixas.",
            }
        )
    if category_totals:
        top_value = max(category_totals.values())
        if outflow > 0 and top_value / outflow > 0.45:
            insights.append(
                {
                    "type": "warning",
                    "title": "Concentracao por categoria",
                    "detail": "Uma unica categoria concentra grande parte dos gastos.",
                }
            )
    if inflow > outflow:
        insights.append(
            {
                "type": "positive",
                "title": "Saldo positivo",
                "detail": "Voce esta gastando menos do que recebe.",
            }
        )

    overdue = [entry for entry in entries if entry.status == EntryStatus.OVERDUE]
    if overdue:
        insights.append(
            {
                "type": "warning",
                "title": "Contas vencidas",
                "detail": f"{len(overdue)} lancamento(s) vencido(s) no periodo.",
            }
        )

    return insights


def compute_alerts(entries: Iterable[FinancialEntry]):
    today = date.today()
    upcoming_limit = today + timedelta(days=7)
    alerts = []
    for entry in entries:
        if entry.due_date is None:
            continue
        if entry.status in {EntryStatus.PAID, EntryStatus.RECEIVED}:
            continue
        if entry.due_date < today:
            alerts.append(
                {
                    "title": entry.description,
                    "due_date": entry.due_date.isoformat(),
                    "severity": "overdue",
                }
            )
        elif today <= entry.due_date <= upcoming_limit:
            alerts.append(
                {
                    "title": entry.description,
                    "due_date": entry.due_date.isoformat(),
                    "severity": "upcoming",
                }
            )
    return alerts

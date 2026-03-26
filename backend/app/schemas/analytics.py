from typing import List, Optional

from pydantic import BaseModel


class Overview(BaseModel):
    total_income: float
    total_expense: float
    total_payable: float
    total_receivable: float
    balance: float
    savings_progress: float
    top_category: Optional[str]
    health_status: str


class SeriesPoint(BaseModel):
    label: str
    income: float
    expense: float


class CategoryBreakdown(BaseModel):
    name: str
    value: float
    color: Optional[str] = None


class FixedVariableBreakdown(BaseModel):
    fixed: float
    variable: float


class InsightItem(BaseModel):
    type: str
    title: str
    detail: str


class AlertItem(BaseModel):
    title: str
    due_date: Optional[str] = None
    severity: str


class DashboardResponse(BaseModel):
    overview: Overview
    series: List[SeriesPoint]
    categories: List[CategoryBreakdown]
    fixed_variable: FixedVariableBreakdown
    recent_entries: List[dict]
    goals: List[dict]
    insights: List[InsightItem]
    alerts: List[AlertItem]

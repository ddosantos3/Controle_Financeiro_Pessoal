from datetime import date
from typing import Optional

from pydantic import BaseModel, Field

from app.models.goal import GoalStatus


class GoalBase(BaseModel):
    title: str = Field(min_length=2, max_length=180)
    target_amount: float = Field(gt=0)
    current_amount: float = Field(ge=0, default=0)
    start_date: Optional[date] = None
    end_date: Optional[date] = None
    status: GoalStatus


class GoalCreate(GoalBase):
    pass


class GoalUpdate(BaseModel):
    title: Optional[str] = Field(default=None, min_length=2, max_length=180)
    target_amount: Optional[float] = Field(default=None, gt=0)
    current_amount: Optional[float] = Field(default=None, ge=0)
    start_date: Optional[date] = None
    end_date: Optional[date] = None
    status: Optional[GoalStatus] = None


class GoalOut(GoalBase):
    id: str

    class Config:
        from_attributes = True

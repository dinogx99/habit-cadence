from __future__ import annotations

from datetime import date, datetime
from typing import Any, Literal

from pydantic import BaseModel, Field

class GoalRecord(BaseModel):
    id: int
    is_completed: bool = False
    created_at: datetime | None = None


class HabitRecord(BaseModel):
    id: int
    is_active: bool = True
    created_at: datetime | None = None


class DailyLogRecord(BaseModel):
    log_date: date
    status: Literal["done", "missed", "partial"]
    goal_id: int | None = None
    habit_id: int | None = None
    created_at: datetime | None = None
    note: str | None = None


class SignalsResult(BaseModel):
    computed_at: datetime
    timezone: str
    streak_goal_days: int = Field(ge=0)
    streak_habit_days: int = Field(ge=0)
    inactivity_days: int = Field(ge=0)
    avg_completion_hour_local: float | None = Field(default=None, ge=0.0, le=23.99)
    low_energy_window: dict[str, Any] = Field(default_factory=dict)
    flags: dict[str, Any] = Field(default_factory=dict)
    risk_level: int = Field(ge=0, le=3)
    completion_rate_7d: float = Field(ge=0.0, le=1.0)
    completion_rate_30d: float = Field(ge=0.0, le=1.0)
    goal_completion_rate_7d: float = Field(ge=0.0, le=1.0)
    habit_completion_rate_7d: float = Field(ge=0.0, le=1.0)
    missed_days_7d: int = Field(ge=0)
    missed_days_30d: int = Field(ge=0)
    active_goal_count: int = Field(ge=0)
    active_habit_count: int = Field(ge=0)

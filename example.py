from datetime import date, datetime, timezone
from models import DailyLogRecord, HabitRecord
from signals import compute_signals

logs = [
    DailyLogRecord(log_date=date(2026, 1, day), status=status, habit_id=1)
    for day, status in enumerate(["missed", "partial", "done"], 1)
]
metrics = compute_signals(
    goals=[], habits=[HabitRecord(id=1)], daily_logs=logs,
    timezone_name="UTC", now_utc=datetime(2026, 1, 3, 12, tzinfo=timezone.utc)
)
assert metrics.streak_habit_days == 2
assert metrics.completion_rate_7d == 0.5
print(metrics.model_dump_json(indent=2))

# Habit Cadence

Compute streaks, weighted completion rates and logging intervals from daily habit and goal records.

## Run the example

Use Python 3.11+ in a virtual environment.

~~~sh
python -m pip install -r requirements.txt
python example.py
~~~

Three entries illustrate the difference between a streak and a completion rate. A miss followed by partial and full completion produces a two-day streak and a score of 0.5.

## Interpret the results

- Streaks start today and count days with any full or partial completion for the category.
- Rates average logged entries over 7 or 30 days. Missing entries do not count as misses.
- Regularity is based on the spread of gaps between distinct activity dates.
- The low-energy window is the least frequent **observed** four-hour completion bucket. It cannot measure energy. Flags and risk levels are heuristic summaries of logging activity.

Supply local calendar dates, timezone-aware timestamps and an IANA timezone. Unknown timezone names fall back to UTC. Pass a fixed now_utc for reproducible reports. All processing runs in memory.

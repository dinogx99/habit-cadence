# <img src="assets/readme/icon.svg" width="36" alt="Habit Cadence icon"> Habit Cadence

Compute streaks, weighted completion rates and logging intervals from daily goals and habits. All calculations run in memory.

<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/readme/hero.svg">
  <img src="assets/readme/hero.gif" width="100%" alt="Missed, partial and done entries yield a two-day streak and a 0.5 completion rate.">
</picture>

## A two-day streak with 50% completion

| Day | Entry | Credit | Counts toward a streak |
| --- | --- | ---: | --- |
| 1 | Missed | 0 | No |
| 2 | Partial | 0.5 | Yes |
| 3 | Done | 1 | Yes |

The streak covers the last two days. The rate averages all three logged entries, giving `1.5 / 3 = 0.5`.

## Reproduce the calculation

Use Python 3.11+ in a virtual environment.

~~~sh
python -m pip install -r requirements.txt
python example.py
~~~

Start from [the worked example](example.py) to supply your own records. Use local calendar dates, timezone-aware timestamps and an IANA timezone. Unknown timezone names fall back to UTC. Set `now_utc` to a fixed instant to reproduce a report.

## Read the metrics

- **Streaks** start today and count consecutive days with a full or partial completion in the category.
- **Rates** cover 7 or 30 days. Unlogged days do not count as misses.
- **Regularity** uses the spread of gaps between distinct activity dates.
- **Low-energy window** means the least frequent observed four-hour completion bucket. It cannot measure energy. Flags and risk levels are heuristics about logging activity.

[Static banner](assets/readme/hero.svg)

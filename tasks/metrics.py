"""Dashboard statistics and Kanban flow metrics.

All numbers are computed per user. The data set of one student is small, so the
calculations are done in Python, which keeps them identical on SQLite and MySQL.
"""

from dataclasses import dataclass
from datetime import timedelta

from django.utils import timezone

from accounts.models import get_profile
from tasks.models import Subject, Task


@dataclass(frozen=True)
class FlowMetrics:
    wip: int
    wip_limit: int
    throughput_7d: int  # tasks finished in the last 7 days
    avg_lead_time_days: float | None  # created -> done, last 30 days
    avg_cycle_time_days: float | None  # started -> done, last 30 days
    sample_size: int  # how many finished tasks the averages are based on


def _avg_days(durations) -> float | None:
    durations = [d for d in durations if d is not None]
    if not durations:
        return None
    seconds = sum(d.total_seconds() for d in durations) / len(durations)
    return round(seconds / 86400, 1)


def flow_metrics(user, now=None) -> FlowMetrics:
    now = now or timezone.now()
    tasks = Task.objects.for_user(user)
    finished_30d = list(tasks.done().filter(completed_at__gte=now - timedelta(days=30)))
    return FlowMetrics(
        wip=tasks.in_progress().count(),
        wip_limit=get_profile(user).wip_limit,
        throughput_7d=tasks.done().filter(completed_at__gte=now - timedelta(days=7)).count(),
        avg_lead_time_days=_avg_days(t.lead_time for t in finished_30d),
        avg_cycle_time_days=_avg_days(t.cycle_time for t in finished_30d),
        sample_size=len(finished_30d),
    )


def summary(user, today=None) -> dict:
    """Headline numbers for the dashboard tiles."""
    today = today or timezone.localdate()
    tasks = Task.objects.for_user(user)
    total = tasks.count()
    done = tasks.done().count()
    return {
        "total": total,
        "open": total - done,
        "done": done,
        "overdue": tasks.overdue(today).count(),
        "due_week": tasks.due_within(7, today).count(),
        "completion_pct": round(done * 100 / total) if total else 0,
    }


def workload(user, days: int = 7, today=None) -> dict:
    """Planned effort for open tasks due in the next *days* days vs weekly capacity."""
    today = today or timezone.localdate()
    open_soon = Task.objects.for_user(user).due_within(days, today)
    planned = sum(t.estimated_hours or 0 for t in open_soon)
    unestimated = sum(1 for t in open_soon if not t.estimated_hours)
    capacity = get_profile(user).weekly_capacity_hours
    pct = round(planned * 100 / capacity) if capacity else 0
    if pct > 100:
        level = "critical"
    elif pct >= 80:
        level = "warning"
    else:
        level = "ok"
    return {
        "planned_hours": planned,
        "capacity_hours": capacity,
        "pct": pct,
        "bar_pct": min(pct, 100),
        "level": level,
        "unestimated": unestimated,
    }


def subject_progress(user) -> list[dict]:
    """Done / total per subject, for the progress list on the dashboard."""
    rows = []
    for subject in Subject.objects.filter(owner=user):
        subject_tasks = Task.objects.filter(owner=user, subject=subject)
        total = subject_tasks.count()
        if not total:
            continue
        done = subject_tasks.done().count()
        rows.append(
            {
                "subject": subject,
                "total": total,
                "done": done,
                "pct": round(done * 100 / total),
            }
        )
    rows.sort(key=lambda r: (-r["total"], r["subject"].name))
    return rows

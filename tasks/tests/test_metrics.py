"""Dashboard statistics and Kanban flow metrics (US-07, US-12)."""

from datetime import timedelta

from django.test import TestCase
from django.utils import timezone

from accounts.models import get_profile
from tasks import metrics
from tasks.models import Task
from tasks.tests.factories import make_subject, make_task, make_user


def finished(user, created_ago, started_ago, completed_ago):
    task = make_task(user, status=Task.Status.DONE)
    now = timezone.now()
    Task.objects.filter(pk=task.pk).update(
        created_at=now - timedelta(days=created_ago),
        started_at=now - timedelta(days=started_ago),
        completed_at=now - timedelta(days=completed_ago),
    )
    return task


class FlowMetricsTests(TestCase):
    def test_no_finished_tasks(self):
        flow = metrics.flow_metrics(make_user())
        self.assertEqual((flow.throughput_7d, flow.avg_lead_time_days, flow.avg_cycle_time_days), (0, None, None))

    def test_averages_and_throughput(self):  # AC-12.2
        user = make_user()
        finished(user, created_ago=6, started_ago=3, completed_ago=1)  # lead 5, cycle 2
        finished(user, created_ago=10, started_ago=5, completed_ago=3)  # lead 7, cycle 2
        finished(user, created_ago=40, started_ago=35, completed_ago=20)  # 20 days ago: not in 7-day throughput
        finished(user, created_ago=90, started_ago=80, completed_ago=60)  # outside the 30-day window
        make_task(user, status=Task.Status.IN_PROGRESS)
        flow = metrics.flow_metrics(user)
        self.assertEqual(flow.throughput_7d, 2)
        self.assertEqual(flow.sample_size, 3)
        self.assertEqual(flow.avg_lead_time_days, round((5 + 7 + 20) / 3, 1))
        self.assertEqual(flow.avg_cycle_time_days, round((2 + 2 + 15) / 3, 1))
        self.assertEqual((flow.wip, flow.wip_limit), (1, 3))


class SummaryTests(TestCase):
    def test_summary_counts(self):  # AC-07.1
        user = make_user()
        make_task(user, due_in=-1)
        make_task(user, due_in=3)
        make_task(user, due_in=20)
        make_task(user, status=Task.Status.DONE)
        s = metrics.summary(user)
        self.assertEqual(s, {"total": 4, "open": 3, "done": 1, "overdue": 1, "due_week": 1, "completion_pct": 25})

    def test_summary_for_new_user(self):
        self.assertEqual(metrics.summary(make_user())["completion_pct"], 0)


class WorkloadTests(TestCase):
    def setUp(self):
        self.user = make_user()
        profile = get_profile(self.user)
        profile.weekly_capacity_hours = 10
        profile.save()

    def test_levels(self):  # AC-07.3
        make_task(self.user, due_in=1, estimated_hours=5)
        self.assertEqual(metrics.workload(self.user)["level"], "ok")
        make_task(self.user, due_in=2, estimated_hours=3)
        w = metrics.workload(self.user)
        self.assertEqual((w["planned_hours"], w["pct"], w["level"]), (8, 80, "warning"))
        make_task(self.user, due_in=3, estimated_hours=4)
        w = metrics.workload(self.user)
        self.assertEqual((w["pct"], w["bar_pct"], w["level"]), (120, 100, "critical"))

    def test_ignores_done_late_and_counts_unestimated(self):
        make_task(self.user, due_in=1, estimated_hours=5, status=Task.Status.DONE)
        make_task(self.user, due_in=30, estimated_hours=5)
        make_task(self.user, due_in=2)
        w = metrics.workload(self.user)
        self.assertEqual((w["planned_hours"], w["unestimated"]), (0, 1))


class SubjectProgressTests(TestCase):
    def test_progress_per_subject(self):  # AC-07.4
        user = make_user()
        db = make_subject(user, name="Databases")
        make_subject(user, name="Empty subject")
        make_task(user, subject=db, status=Task.Status.DONE)
        make_task(user, subject=db)
        rows = metrics.subject_progress(user)
        self.assertEqual(len(rows), 1, "subjects without tasks are not listed")
        row = rows[0]
        self.assertEqual((row["subject"].name, row["done"], row["total"], row["pct"]), ("Databases", 1, 2, 50))

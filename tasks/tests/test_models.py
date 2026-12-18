"""Unit tests of the domain model (US-05, US-12, deadline rules)."""

from datetime import timedelta

from django.db import IntegrityError
from django.test import TestCase
from django.utils import timezone

from tasks.models import SUBJECT_PALETTE, Subject, Task, next_subject_color
from tasks.tests.factories import make_subject, make_task, make_user


class TaskTimestampTests(TestCase):
    """AC-12.1 - workflow timestamps are maintained automatically."""

    @classmethod
    def setUpTestData(cls):
        cls.user = make_user()

    def test_new_task_has_no_workflow_timestamps(self):
        task = make_task(self.user)
        self.assertIsNone(task.started_at)
        self.assertIsNone(task.completed_at)

    def test_moving_to_in_progress_sets_started_at_once(self):  # AC-12.1
        task = make_task(self.user)
        task.status = Task.Status.IN_PROGRESS
        task.save()
        first_start = task.started_at
        self.assertIsNotNone(first_start)
        task.status = Task.Status.TODO
        task.save()
        task.status = Task.Status.IN_PROGRESS
        task.save()
        self.assertEqual(task.started_at, first_start, "started_at must keep the first start")

    def test_done_sets_completed_at_and_reopen_clears_it(self):  # AC-12.1
        task = make_task(self.user)
        task.status = Task.Status.DONE
        task.save()
        self.assertIsNotNone(task.completed_at)
        self.assertIsNotNone(task.started_at, "a task finished directly gets started_at too")
        task.status = Task.Status.TODO
        task.save()
        self.assertIsNone(task.completed_at)

    def test_update_fields_with_status_also_saves_timestamps(self):
        task = make_task(self.user)
        task.status = Task.Status.DONE
        task.save(update_fields=["status"])
        task.refresh_from_db()
        self.assertIsNotNone(task.completed_at)

    def test_lead_and_cycle_time(self):
        task = make_task(self.user, status=Task.Status.DONE)
        now = timezone.now()
        Task.objects.filter(pk=task.pk).update(
            created_at=now - timedelta(days=5), started_at=now - timedelta(days=2), completed_at=now
        )
        task.refresh_from_db()
        self.assertEqual(task.lead_time.days, 5)
        self.assertEqual(task.cycle_time.days, 2)

    def test_lead_time_is_none_until_done(self):
        task = make_task(self.user)
        self.assertIsNone(task.lead_time)
        self.assertIsNone(task.cycle_time)


class DeadlineTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.user = make_user()

    def test_overdue_only_when_open_and_past(self):
        self.assertTrue(make_task(self.user, due_in=-1).is_overdue)
        self.assertFalse(make_task(self.user, due_in=-1, status=Task.Status.DONE).is_overdue)
        self.assertFalse(make_task(self.user, due_in=0).is_overdue)
        self.assertFalse(make_task(self.user).is_overdue)

    def test_due_soon_window(self):
        self.assertTrue(make_task(self.user, due_in=0).is_due_soon)
        self.assertTrue(make_task(self.user, due_in=3).is_due_soon)
        self.assertFalse(make_task(self.user, due_in=4).is_due_soon)

    def test_days_until_due(self):
        self.assertEqual(make_task(self.user, due_in=5).days_until_due, 5)
        self.assertIsNone(make_task(self.user).days_until_due)

    def test_deadline_badge_labels(self):
        cases = {
            -3: ("critical", "Overdue by 3 days"),
            -1: ("critical", "Overdue by 1 day"),
            0: ("warning", "Due today"),
            1: ("warning", "Due tomorrow"),
            2: ("warning", "Due in 2 days"),
        }
        for due_in, (css, label) in cases.items():
            with self.subTest(due_in=due_in):
                badge = make_task(self.user, due_in=due_in).deadline_badge()
                self.assertEqual((badge["css"], badge["label"]), (css, label))
        self.assertEqual(make_task(self.user).deadline_badge()["label"], "No deadline")
        self.assertEqual(make_task(self.user, due_in=10).deadline_badge()["css"], "neutral")
        self.assertEqual(make_task(self.user, due_in=-5, status=Task.Status.DONE).deadline_badge()["label"], "Done")


class QuerySetTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.user = make_user()
        cls.other = make_user()
        cls.overdue = make_task(cls.user, due_in=-2)
        cls.this_week = make_task(cls.user, due_in=3)
        cls.later = make_task(cls.user, due_in=30)
        cls.done = make_task(cls.user, due_in=-1, status=Task.Status.DONE)
        cls.no_date = make_task(cls.user)
        make_task(cls.other, due_in=-2)

    def test_for_user_is_scoped(self):
        self.assertEqual(Task.objects.for_user(self.user).count(), 5)

    def test_overdue(self):
        self.assertQuerySetEqual(Task.objects.for_user(self.user).overdue(), [self.overdue])

    def test_due_within(self):
        self.assertQuerySetEqual(Task.objects.for_user(self.user).due_within(7), [self.this_week])

    def test_by_deadline_puts_tasks_without_date_last(self):
        ordered = list(Task.objects.for_user(self.user).open().by_deadline())
        self.assertEqual(ordered[-1], self.no_date)
        self.assertEqual(ordered[0], self.overdue)


class SubjectTests(TestCase):
    def test_subject_name_unique_per_owner(self):
        user = make_user()
        make_subject(user, name="Databases")
        with self.assertRaises(IntegrityError):
            Subject.objects.create(owner=user, name="Databases")

    def test_same_name_allowed_for_different_students(self):
        make_subject(make_user(), name="Databases")
        make_subject(make_user(), name="Databases")
        self.assertEqual(Subject.objects.filter(name="Databases").count(), 2)

    def test_next_subject_color_follows_fixed_palette_order(self):
        user = make_user()
        self.assertEqual(next_subject_color(user), SUBJECT_PALETTE[0])
        make_subject(user)
        self.assertEqual(next_subject_color(user), SUBJECT_PALETTE[1])

    def test_str(self):
        user = make_user()
        self.assertEqual(str(make_subject(user, name="Networks")), "Networks")
        self.assertEqual(str(make_task(user, title="Lab 3")), "Lab 3")

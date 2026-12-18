"""Form validation rules (US-02, US-03, US-04, US-08)."""

from datetime import timedelta

from django.test import TestCase
from django.utils import timezone

from accounts.models import get_profile
from tasks.forms import SubjectForm, TaskForm
from tasks.models import Task
from tasks.tests.factories import make_subject, make_task, make_user


def task_data(**overrides):
    data = {
        "title": "Write lab report",
        "kind": Task.Kind.LAB,
        "priority": Task.Priority.MEDIUM,
        "status": Task.Status.TODO,
        "due_date": (timezone.localdate() + timedelta(days=3)).isoformat(),
        "estimated_hours": 2,
        "description": "",
        "subject": "",
    }
    data.update(overrides)
    return data


class TaskFormTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.user = make_user()

    def test_valid_task(self):  # AC-03.1
        form = TaskForm(task_data(), user=self.user)
        self.assertTrue(form.is_valid(), form.errors)
        task = form.save()
        self.assertEqual(task.owner, self.user)

    def test_blank_title_rejected(self):  # AC-03.2
        form = TaskForm(task_data(title="   "), user=self.user)
        self.assertFalse(form.is_valid())
        self.assertIn("title", form.errors)

    def test_past_due_date_rejected_for_new_task(self):  # AC-03.3
        yesterday = (timezone.localdate() - timedelta(days=1)).isoformat()
        form = TaskForm(task_data(due_date=yesterday), user=self.user)
        self.assertFalse(form.is_valid())
        self.assertIn("cannot be in the past", form.errors["due_date"][0])

    def test_today_is_allowed(self):
        form = TaskForm(task_data(due_date=timezone.localdate().isoformat()), user=self.user)
        self.assertTrue(form.is_valid(), form.errors)

    def test_overdue_task_can_be_edited_without_changing_its_date(self):  # AC-04.2
        task = make_task(self.user, due_in=-3)
        form = TaskForm(task_data(title="Renamed", due_date=task.due_date.isoformat()), instance=task, user=self.user)
        self.assertTrue(form.is_valid(), form.errors)

    def test_cannot_move_existing_deadline_into_the_past(self):
        task = make_task(self.user, due_in=5)
        past = (timezone.localdate() - timedelta(days=2)).isoformat()
        form = TaskForm(task_data(due_date=past), instance=task, user=self.user)
        self.assertFalse(form.is_valid())

    def test_only_own_subjects_can_be_chosen(self):  # AC-03.4
        foreign_subject = make_subject(make_user())
        form = TaskForm(task_data(subject=foreign_subject.pk), user=self.user)
        self.assertFalse(form.is_valid())
        self.assertIn("subject", form.errors)

    def test_estimate_range(self):
        self.assertFalse(TaskForm(task_data(estimated_hours=0), user=self.user).is_valid())
        self.assertFalse(TaskForm(task_data(estimated_hours=101), user=self.user).is_valid())

    def test_wip_limit_enforced_in_form(self):  # AC-08.5
        profile = get_profile(self.user)
        profile.wip_limit = 1
        profile.save()
        make_task(self.user, status=Task.Status.IN_PROGRESS)
        form = TaskForm(task_data(status=Task.Status.IN_PROGRESS), user=self.user)
        self.assertFalse(form.is_valid())
        self.assertIn("WIP limit reached", form.errors["status"][0])

    def test_editing_task_already_in_progress_is_allowed_at_limit(self):  # AC-08.4
        profile = get_profile(self.user)
        profile.wip_limit = 1
        profile.save()
        task = make_task(self.user, status=Task.Status.IN_PROGRESS)
        form = TaskForm(task_data(title="New title", status=Task.Status.IN_PROGRESS), instance=task, user=self.user)
        self.assertTrue(form.is_valid(), form.errors)


class SubjectFormTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.user = make_user()

    def test_valid_subject(self):  # AC-02.1
        form = SubjectForm({"name": "Databases", "color": "#257de0"}, user=self.user)
        self.assertTrue(form.is_valid(), form.errors)
        self.assertEqual(form.save().owner, self.user)

    def test_duplicate_name_is_case_insensitive(self):  # AC-02.2
        make_subject(self.user, name="Databases")
        form = SubjectForm({"name": "databases", "color": "#257de0"}, user=self.user)
        self.assertFalse(form.is_valid())

    def test_renaming_to_own_name_is_fine(self):
        subject = make_subject(self.user, name="Networks")
        form = SubjectForm({"name": "Networks", "color": "#00b894"}, instance=subject, user=self.user)
        self.assertTrue(form.is_valid(), form.errors)

    def test_invalid_colour_rejected(self):
        form = SubjectForm({"name": "Maths", "color": "red"}, user=self.user)
        self.assertFalse(form.is_valid())
        self.assertIn("color", form.errors)

    def test_blank_name_rejected(self):
        self.assertFalse(SubjectForm({"name": "  ", "color": "#257de0"}, user=self.user).is_valid())

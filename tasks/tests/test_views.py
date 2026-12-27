"""Integration tests of the HTML views (request -> view -> template -> database)."""

from datetime import date, timedelta

from django.test import TestCase
from django.urls import reverse
from django.utils import timezone

from tasks.models import Subject, Task
from tasks.tests.factories import make_subject, make_task, make_user


class LoggedInTestCase(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.user = make_user()

    def setUp(self):
        self.client.force_login(self.user)


class HomeTests(TestCase):
    def test_anonymous_sees_landing_page(self):
        response = self.client.get(reverse("home"))
        self.assertContains(response, "Plan your semester")

    def test_logged_in_user_goes_to_dashboard(self):
        self.client.force_login(make_user())
        self.assertRedirects(self.client.get(reverse("home")), reverse("dashboard"))


class TaskCrudTests(LoggedInTestCase):
    def test_create_task(self):  # AC-03.1
        due = (timezone.localdate() + timedelta(days=2)).isoformat()
        response = self.client.post(
            reverse("task_create"),
            {"title": "Prepare slides", "kind": "project", "priority": 3, "status": "todo", "due_date": due},
            follow=True,
        )
        task = Task.objects.get(title="Prepare slides")
        self.assertEqual(task.owner, self.user)
        self.assertRedirects(response, task.get_absolute_url())
        self.assertContains(response, "was created")

    def test_create_form_can_be_prefilled_from_calendar(self):  # AC-09.3
        response = self.client.get(reverse("task_create") + "?due_date=2030-01-15&status=in_progress")
        self.assertContains(response, 'value="2030-01-15"')

    def test_create_respects_safe_next(self):
        due = (timezone.localdate() + timedelta(days=2)).isoformat()
        response = self.client.post(
            reverse("task_create"),
            {"title": "A", "kind": "lab", "priority": 2, "status": "todo", "due_date": due, "next": "/board/"},
        )
        self.assertRedirects(response, reverse("board"))

    def test_invalid_task_shows_errors(self):  # AC-03.2
        data = {"title": "", "kind": "lab", "priority": 2, "status": "todo"}
        response = self.client.post(reverse("task_create"), data)
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "This field is required")
        self.assertFalse(Task.objects.exists())

    def test_detail_and_update(self):  # AC-04.1
        task = make_task(self.user, title="Old title", due_in=4)
        self.assertContains(self.client.get(task.get_absolute_url()), "Old title")
        response = self.client.post(
            reverse("task_update", args=[task.pk]),
            {
                "title": "New title",
                "kind": "exam",
                "priority": 1,
                "status": "todo",
                "due_date": task.due_date.isoformat(),
            },
        )
        self.assertRedirects(response, task.get_absolute_url())
        task.refresh_from_db()
        self.assertEqual((task.title, task.kind), ("New title", "exam"))

    def test_update_page_renders(self):
        task = make_task(self.user)
        self.assertContains(self.client.get(reverse("task_update", args=[task.pk])), "Save changes")

    def test_delete_needs_confirmation(self):  # AC-04.3
        task = make_task(self.user, title="To delete")
        response = self.client.get(reverse("task_delete", args=[task.pk]))
        self.assertContains(response, "cannot be undone")
        self.assertTrue(Task.objects.filter(pk=task.pk).exists())
        response = self.client.post(reverse("task_delete", args=[task.pk]))
        self.assertRedirects(response, reverse("task_list"))
        self.assertFalse(Task.objects.filter(pk=task.pk).exists())

    def test_toggle_done_and_reopen(self):  # AC-05.1, AC-05.2
        task = make_task(self.user)
        self.client.post(reverse("task_toggle_done", args=[task.pk]))
        task.refresh_from_db()
        self.assertEqual(task.status, Task.Status.DONE)
        self.assertIsNotNone(task.completed_at)
        self.client.post(reverse("task_toggle_done", args=[task.pk]))
        task.refresh_from_db()
        self.assertEqual(task.status, Task.Status.TODO)
        self.assertIsNone(task.completed_at)

    def test_toggle_requires_post(self):
        task = make_task(self.user)
        self.assertEqual(self.client.get(reverse("task_toggle_done", args=[task.pk])).status_code, 405)


class TaskListTests(LoggedInTestCase):
    @classmethod
    def setUpTestData(cls):
        super().setUpTestData()
        cls.db = make_subject(cls.user, name="Databases")
        cls.net = make_subject(cls.user, name="Networks")
        cls.t_sql = make_task(
            cls.user, title="SQL joins", description="inner join", subject=cls.db, due_in=-1, priority=2
        )
        cls.t_vlan = make_task(cls.user, title="VLAN lab", subject=cls.net, due_in=2, priority=3, kind="lab")
        cls.t_read = make_task(cls.user, title="Read chapter 5", subject=cls.net, kind="reading", priority=1)
        cls.t_done = make_task(cls.user, title="ERD diagram", subject=cls.db, due_in=-5, status=Task.Status.DONE)

    def titles(self, query=""):
        response = self.client.get(reverse("task_list") + query)
        return [t.title for t in response.context["page"].object_list]

    def test_open_tasks_listed_before_done_tasks(self):  # AC-06.3
        self.assertEqual(self.titles(), ["SQL joins", "VLAN lab", "Read chapter 5", "ERD diagram"])

    def test_search_title_and_description(self):  # AC-06.1
        self.assertEqual(self.titles("?q=vlan"), ["VLAN lab"])
        self.assertEqual(self.titles("?q=inner"), ["SQL joins"])

    def test_search_matches_subject_name(self):  # AC-06.1
        self.assertEqual(self.titles("?q=networks"), ["VLAN lab", "Read chapter 5"])

    def test_filters(self):  # AC-06.2
        self.assertEqual(self.titles(f"?subject={self.net.pk}"), ["VLAN lab", "Read chapter 5"])
        self.assertEqual(self.titles("?status=done"), ["ERD diagram"])
        self.assertEqual(self.titles("?priority=3"), ["VLAN lab"])
        self.assertEqual(self.titles("?kind=reading"), ["Read chapter 5"])
        self.assertEqual(self.titles("?due=overdue"), ["SQL joins"])
        self.assertEqual(self.titles("?due=week"), ["VLAN lab"])
        self.assertEqual(self.titles("?due=none"), ["Read chapter 5"])

    def test_sorting(self):
        self.assertEqual(self.titles("?sort=priority")[0], "VLAN lab")
        self.assertEqual(self.titles("?sort=title"), ["Read chapter 5", "SQL joins", "VLAN lab", "ERD diagram"])
        self.assertEqual(self.titles("?sort=newest")[0], "ERD diagram")

    def test_invalid_filter_value_is_ignored(self):
        self.assertEqual(len(self.titles("?status=bogus")), 4)

    def test_empty_result_message(self):
        response = self.client.get(reverse("task_list") + "?q=nothing-matches")
        self.assertContains(response, "No tasks match these filters")

    def test_pagination(self):  # AC-06.4
        for i in range(15):
            make_task(self.user, title=f"Extra {i:02d}")
        response = self.client.get(reverse("task_list"))
        self.assertEqual(len(response.context["page"].object_list), 12)
        self.assertContains(response, "Page 1 of 2")
        response = self.client.get(reverse("task_list") + "?page=2")
        self.assertEqual(len(response.context["page"].object_list), 7)


class DashboardTests(LoggedInTestCase):
    def test_empty_dashboard_shows_onboarding(self):
        response = self.client.get(reverse("dashboard"))
        self.assertContains(response, "set up your semester")

    def test_dashboard_numbers(self):  # AC-07.1, AC-07.2
        make_task(self.user, title="Overdue one", due_in=-1)
        make_task(self.user, title="Due soon", due_in=2)
        make_task(self.user, title="Finished", status=Task.Status.DONE)
        response = self.client.get(reverse("dashboard"))
        summary = response.context["summary"]
        self.assertEqual((summary["open"], summary["overdue"], summary["due_week"], summary["done"]), (2, 1, 1, 1))
        self.assertEqual(response.context["flow"].throughput_7d, 1)
        self.assertEqual([t.title for t in response.context["upcoming"]], ["Due soon"])
        self.assertContains(response, "Overdue one")


class BoardTests(LoggedInTestCase):
    def test_board_has_three_columns_with_my_tasks(self):  # AC-08.1
        make_task(self.user, title="Todo task")
        make_task(self.user, title="Doing task", status=Task.Status.IN_PROGRESS)
        make_task(self.user, title="Done task", status=Task.Status.DONE)
        make_task(make_user(), title="Someone else's task")
        response = self.client.get(reverse("board"))
        columns = {c["status"]: [t.title for t in c["tasks"]] for c in response.context["columns"]}
        self.assertEqual(columns, {"todo": ["Todo task"], "in_progress": ["Doing task"], "done": ["Done task"]})
        self.assertNotContains(response, "Someone else")
        self.assertContains(response, "WIP 1 / 3")

    def test_board_subject_filter(self):
        subject = make_subject(self.user)
        make_task(self.user, title="In subject", subject=subject)
        make_task(self.user, title="Outside")
        response = self.client.get(reverse("board") + f"?subject={subject.pk}")
        self.assertContains(response, "In subject")
        self.assertNotContains(response, "Outside")

    def test_board_unknown_subject_is_404(self):
        foreign = make_subject(make_user())
        self.assertEqual(self.client.get(reverse("board") + f"?subject={foreign.pk}").status_code, 404)
        self.assertEqual(self.client.get(reverse("board") + "?subject=abc").status_code, 404)

    def test_done_column_shows_only_recent_cards(self):
        for _ in range(10):
            make_task(self.user, status=Task.Status.DONE)
        response = self.client.get(reverse("board"))
        done = response.context["columns"][2]
        self.assertEqual((len(done["tasks"]), done["hidden"]), (8, 2))


class CalendarTests(LoggedInTestCase):
    def test_current_month_shows_task_on_its_day(self):  # AC-09.1
        task = make_task(self.user, title="Calendar task", due_in=1)
        response = self.client.get(reverse("calendar"))
        self.assertContains(response, "Calendar task")
        days = [d for week in response.context["grid"] for d in week if d["tasks"]]
        self.assertEqual(days[0]["date"], task.due_date)

    def test_grid_starts_on_monday(self):
        response = self.client.get(reverse("calendar_month", args=[2026, 12]))
        first = response.context["grid"][0][0]["date"]
        self.assertEqual(first.weekday(), 0)
        self.assertEqual(first, date(2026, 11, 30))

    def test_navigation_across_years(self):  # AC-09.2
        response = self.client.get(reverse("calendar_month", args=[2026, 12]))
        self.assertEqual(response.context["next_month"], date(2027, 1, 1))
        response = self.client.get(reverse("calendar_month", args=[2027, 1]))
        self.assertEqual(response.context["prev_month"], date(2026, 12, 1))

    def test_invalid_month_is_404(self):  # AC-09.2
        self.assertEqual(self.client.get(reverse("calendar_month", args=[2026, 13])).status_code, 404)


class SubjectViewTests(LoggedInTestCase):
    def test_create_and_list(self):  # AC-02.1
        response = self.client.post(reverse("subject_list"), {"name": "Databases", "color": "#f47230"}, follow=True)
        self.assertContains(response, "Databases")
        self.assertTrue(Subject.objects.filter(owner=self.user, name="Databases").exists())

    def test_add_form_suggests_next_palette_colour(self):
        response = self.client.get(reverse("subject_list"))
        self.assertEqual(response.context["form"].initial["color"], "#257de0")

    def test_update(self):
        subject = make_subject(self.user, name="Old")
        self.client.post(reverse("subject_update", args=[subject.pk]), {"name": "New", "color": "#00b894"})
        subject.refresh_from_db()
        self.assertEqual(subject.name, "New")
        self.assertContains(self.client.get(reverse("subject_update", args=[subject.pk])), "Edit subject")

    def test_delete_keeps_tasks(self):  # AC-02.3
        subject = make_subject(self.user)
        task = make_task(self.user, subject=subject)
        confirm_page = self.client.get(reverse("subject_delete", args=[subject.pk]))
        self.assertContains(confirm_page, "will be <strong>kept</strong>")
        self.client.post(reverse("subject_delete", args=[subject.pk]))
        task.refresh_from_db()
        self.assertIsNone(task.subject)

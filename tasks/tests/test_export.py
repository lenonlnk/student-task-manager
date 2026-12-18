"""US-10 - calendar (.ics, RFC 5545) and CSV export."""

from django.test import TestCase
from django.urls import reverse

from tasks.ical import build_calendar, escape_text, fold_line
from tasks.models import Task
from tasks.tests.factories import make_subject, make_task, make_user


class IcsHelpersTests(TestCase):
    def test_escape_text(self):  # AC-10.3
        self.assertEqual(escape_text("a,b;c\\d\ne"), "a\\,b\\;c\\\\d\\ne")

    def test_short_lines_are_not_folded(self):
        self.assertEqual(fold_line("SUMMARY:short"), "SUMMARY:short")

    def test_long_lines_folded_at_75_octets(self):  # AC-10.3
        line = "DESCRIPTION:" + "ż" * 100  # 2-byte UTF-8 characters
        folded = fold_line(line)
        physical = folded.split("\r\n")
        self.assertGreater(len(physical), 1)
        for part in physical:
            self.assertLessEqual(len(part.encode("utf-8")), 75)
        self.assertEqual("".join(p[1:] if i else p for i, p in enumerate(physical)), line)


class IcsExportTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.user = make_user()
        subject = make_subject(cls.user, name="Databases")
        cls.open_task = make_task(
            cls.user,
            title="Midterm, part 1; SQL",
            subject=subject,
            due_in=5,
            priority=3,
            estimated_hours=4,
            description="Bring ID",
        )
        make_task(cls.user, title="Finished task", due_in=2, status=Task.Status.DONE)
        make_task(cls.user, title="No deadline task")

    def setUp(self):
        self.client.force_login(self.user)

    def test_download(self):  # AC-10.1
        response = self.client.get(reverse("export_ics"))
        self.assertEqual(response["Content-Type"], "text/calendar; charset=utf-8")
        self.assertIn("attachment", response["Content-Disposition"])
        body = response.content.decode()
        self.assertTrue(body.startswith("BEGIN:VCALENDAR\r\nVERSION:2.0\r\n"))
        self.assertTrue(body.endswith("END:VCALENDAR\r\n"))
        self.assertEqual(body.count("BEGIN:VEVENT"), 1)
        self.assertIn(f"DTSTART;VALUE=DATE:{self.open_task.due_date:%Y%m%d}", body)
        self.assertIn("TRIGGER:-P1D", body)
        self.assertIn("PRIORITY:1", body)
        self.assertIn("SUMMARY:[Databases] Midterm\\, part 1\\; SQL", body)

    def test_done_and_undated_tasks_excluded(self):  # AC-10.2
        body = self.client.get(reverse("export_ics")).content.decode()
        self.assertNotIn("Finished task", body)
        self.assertNotIn("No deadline task", body)

    def test_build_calendar_skips_tasks_without_date(self):
        undated = make_task(self.user)
        self.assertNotIn("BEGIN:VEVENT", build_calendar([undated]))


class CsvExportTests(TestCase):
    def test_csv_contains_header_and_my_tasks_only(self):  # AC-10.4
        user = make_user()
        make_task(user, title="Mine", due_in=1, estimated_hours=2)
        done = make_task(user, title="Mine done", status=Task.Status.DONE)
        make_task(make_user(), title="Not mine")
        self.client.force_login(user)
        response = self.client.get(reverse("export_csv"))
        text = response.content.decode("utf-8-sig")
        self.assertTrue(text.startswith("Title,Subject,Type,Priority,Status"))
        self.assertIn("Mine", text)
        self.assertIn("Mine done", text)
        self.assertNotIn("Not mine", text)
        self.assertIsNotNone(done.completed_at)

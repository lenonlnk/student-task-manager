"""Acceptance test: the complete demo scenario of the sprint review, end to end.

Given a new student
When they register, add a subject, plan tasks, work on the board and export
Then every step behaves as described in the acceptance criteria.
(Runs in-process with Django's test client; see test_e2e_browser.py for the
same journey in a real browser.)
"""

import json
from datetime import timedelta

from django.test import TestCase
from django.urls import reverse
from django.utils import timezone

from tasks.models import Subject, Task


class StudentJourneyTests(TestCase):
    def test_full_journey(self):
        c = self.client
        due = (timezone.localdate() + timedelta(days=2)).isoformat()

        # US-01 register -> logged in -> sent to Subjects
        r = c.post(
            reverse("signup"),
            {
                "username": "lenon",
                "email": "lenon@example.com",
                "password1": "Kanban-2026!",
                "password2": "Kanban-2026!",
            },
        )
        self.assertRedirects(r, reverse("subject_list"))

        # US-02 add a subject
        c.post(reverse("subject_list"), {"name": "Team Project of IT Systems", "color": "#257de0"})
        subject = Subject.objects.get(name="Team Project of IT Systems")

        # US-03 add four tasks
        for title in ["Write SRS", "Draw ERD", "Prepare demo", "Final report"]:
            c.post(
                reverse("task_create"),
                {
                    "title": title,
                    "subject": subject.pk,
                    "kind": "project",
                    "priority": 3,
                    "status": "todo",
                    "due_date": due,
                    "estimated_hours": 3,
                },
            )
        self.assertEqual(Task.objects.count(), 4)

        # US-11 personal WIP limit of 2
        c.post(reverse("settings"), {"wip_limit": 2, "weekly_capacity_hours": 20})

        # US-08 start two tasks on the board, the third start is refused (409)
        ids = list(Task.objects.order_by("pk").values_list("pk", flat=True))

        def move(pk, status):
            return c.post(
                reverse("api_task_status", args=[pk]), json.dumps({"status": status}), content_type="application/json"
            )

        self.assertEqual(move(ids[0], "in_progress").status_code, 200)
        self.assertEqual(move(ids[1], "in_progress").status_code, 200)
        self.assertEqual(move(ids[2], "in_progress").status_code, 409)

        # finishing one frees a slot (pull system)
        self.assertEqual(move(ids[0], "done").status_code, 200)
        self.assertEqual(move(ids[2], "in_progress").status_code, 200)

        # US-07 the dashboard reflects the work
        dash = c.get(reverse("dashboard"))
        self.assertEqual(dash.context["summary"]["done"], 1)
        self.assertEqual(dash.context["flow"].wip, 2)
        self.assertEqual(dash.context["workload"]["planned_hours"], 9)

        # US-10 export the remaining deadlines
        ics = c.get(reverse("export_ics")).content.decode()
        self.assertEqual(ics.count("BEGIN:VEVENT"), 3)

        # log out (POST) -> pages are protected again
        c.post(reverse("logout"))
        self.assertEqual(c.get(reverse("dashboard")).status_code, 302)

"""NFR-02 Performance: pages stay fast with a heavy semester (500 tasks).

The number of SQL queries must not grow with the number of tasks (no "N+1"
problem); this is a deterministic proxy for speed that also works in CI. The
response-time budget is generous so the test is stable on slow machines.
"""

import time

from django.test import TestCase
from django.urls import reverse

from tasks.models import Task
from tasks.tests.factories import make_subject, make_user

TASKS = 500
TIME_BUDGET_SECONDS = 1.0


class PerformanceTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.user = make_user()
        subjects = [make_subject(cls.user, name=f"Subject {i}") for i in range(8)]
        statuses = [Task.Status.TODO, Task.Status.IN_PROGRESS, Task.Status.DONE]
        Task.objects.bulk_create(
            Task(owner=cls.user, title=f"Task {i}", subject=subjects[i % 8], status=statuses[i % 3], estimated_hours=2)
            for i in range(TASKS)
        )

    def setUp(self):
        self.client.force_login(self.user)

    def timed_get(self, url):
        start = time.perf_counter()
        response = self.client.get(url)
        return response, time.perf_counter() - start

    def test_task_list_constant_queries_and_fast(self):
        with self.assertNumQueries(7):
            response, elapsed = self.timed_get(reverse("task_list"))
        self.assertEqual(response.status_code, 200)
        self.assertLess(elapsed, TIME_BUDGET_SECONDS)

    def test_board_constant_queries_and_fast(self):
        # The board renders every open task (333 here) and still needs a fixed number of queries.
        with self.assertNumQueries(10):
            response, elapsed = self.timed_get(reverse("board"))
        self.assertEqual(response.status_code, 200)
        self.assertLess(elapsed, TIME_BUDGET_SECONDS)

    def test_dashboard_fast(self):
        response, elapsed = self.timed_get(reverse("dashboard"))
        self.assertEqual(response.status_code, 200)
        self.assertLess(elapsed, TIME_BUDGET_SECONDS)

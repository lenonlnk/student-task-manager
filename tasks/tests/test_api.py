"""JSON API used by the Kanban board (AC-08.2, AC-08.3)."""

import json

from django.test import Client, TestCase
from django.urls import reverse

from accounts.models import get_profile
from tasks.models import Task
from tasks.tests.factories import make_task, make_user


class StatusApiTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.user = make_user()

    def setUp(self):
        self.client.force_login(self.user)

    def post(self, task, payload, client=None):
        return (client or self.client).post(
            reverse("api_task_status", args=[task.pk]), data=json.dumps(payload), content_type="application/json"
        )

    def test_move_returns_task_and_wip(self):  # AC-08.2
        task = make_task(self.user)
        response = self.post(task, {"status": "in_progress"})
        self.assertEqual(response.status_code, 200)
        body = response.json()
        self.assertEqual(body["task"]["status"], "in_progress")
        self.assertEqual(body["wip"], {"count": 1, "limit": 3})
        self.assertIn("label", body["task"]["badge"])
        task.refresh_from_db()
        self.assertEqual(task.status, Task.Status.IN_PROGRESS)

    def test_wip_limit_returns_409_and_does_not_move(self):  # AC-08.3
        profile = get_profile(self.user)
        profile.wip_limit = 1
        profile.save()
        make_task(self.user, status=Task.Status.IN_PROGRESS)
        task = make_task(self.user)
        response = self.post(task, {"status": "in_progress"})
        self.assertEqual(response.status_code, 409)
        self.assertIn("WIP limit reached", response.json()["error"])
        task.refresh_from_db()
        self.assertEqual(task.status, Task.Status.TODO)

    def test_invalid_status_400(self):
        response = self.post(make_task(self.user), {"status": "archived"})
        self.assertEqual(response.status_code, 400)

    def test_malformed_json_400(self):
        task = make_task(self.user)
        url = reverse("api_task_status", args=[task.pk])
        response = self.client.post(url, data="not json", content_type="application/json")
        self.assertEqual(response.status_code, 400)

    def test_missing_status_key_400(self):
        self.assertEqual(self.post(make_task(self.user), {"state": "done"}).status_code, 400)

    def test_foreign_task_404(self):
        foreign = make_task(make_user())
        self.assertEqual(self.post(foreign, {"status": "done"}).status_code, 404)
        foreign.refresh_from_db()
        self.assertEqual(foreign.status, Task.Status.TODO)

    def test_anonymous_401(self):
        task = make_task(self.user)
        self.assertEqual(self.post(task, {"status": "done"}, client=Client()).status_code, 401)

    def test_get_not_allowed(self):
        task = make_task(self.user)
        self.assertEqual(self.client.get(reverse("api_task_status", args=[task.pk])).status_code, 405)

    def test_csrf_token_required(self):  # NFR-01
        client = Client(enforce_csrf_checks=True)
        client.force_login(self.user)
        task = make_task(self.user)
        self.assertEqual(self.post(task, {"status": "done"}, client=client).status_code, 403)

"""End-to-end test in a real browser (Playwright + Chromium): the Kanban board.

Unit and integration tests cannot execute JavaScript, so this test drives a real
browser against a live server to verify drag & drop, the move buttons and the
WIP-limit rejection exactly as the student experiences them.

It is skipped unless E2E=1 is set, because it needs a browser:
    pip install playwright && python -m playwright install chromium
    E2E=1 python manage.py test tasks.tests.test_e2e_browser       (macOS/Linux)
    set E2E=1 && python manage.py test tasks.tests.test_e2e_browser  (Windows cmd)
Optionally point E2E_BROWSER to an installed Chrome/Chromium executable.
"""

import os
import unittest

from django.contrib.staticfiles.testing import StaticLiveServerTestCase

from accounts.models import get_profile
from tasks.models import Task
from tasks.tests.factories import PASSWORD, make_subject, make_task, make_user

try:
    from playwright.sync_api import expect, sync_playwright
except ImportError:  # pragma: no cover - optional dependency
    sync_playwright = None


@unittest.skipUnless(os.environ.get("E2E") == "1" and sync_playwright, "set E2E=1 and install playwright")
class BoardInBrowserTests(StaticLiveServerTestCase):
    @classmethod
    def setUpClass(cls):
        # Playwright's sync API runs an event loop in this thread; Django's ORM is fine with that here.
        os.environ["DJANGO_ALLOW_ASYNC_UNSAFE"] = "true"
        super().setUpClass()
        cls.pw = sync_playwright().start()
        executable = os.environ.get("E2E_BROWSER") or None
        cls.browser = cls.pw.chromium.launch(executable_path=executable, args=["--no-sandbox"])

    @classmethod
    def tearDownClass(cls):
        cls.browser.close()
        cls.pw.stop()
        super().tearDownClass()

    def setUp(self):
        self.user = make_user("e2e")
        profile = get_profile(self.user)
        profile.wip_limit = 2
        profile.save()
        subject = make_subject(self.user, name="Databases")
        self.a = make_task(self.user, title="Task A", subject=subject, due_in=2)
        self.b = make_task(self.user, title="Task B", subject=subject, due_in=4)
        self.c = make_task(self.user, title="Task C", status=Task.Status.IN_PROGRESS)
        self.page = self.browser.new_page()
        self.page.goto(f"{self.live_server_url}/accounts/login/")
        self.page.fill("#id_username", "e2e")
        self.page.fill("#id_password", PASSWORD)
        self.page.click("button[type=submit]")
        self.page.wait_for_url("**/dashboard/")

    def tearDown(self):
        self.page.close()

    def column(self, status):
        return self.page.locator(f'.column[data-status="{status}"]')

    def test_drag_buttons_and_wip_limit(self):  # AC-08.2, AC-08.3
        page = self.page
        page.goto(f"{self.live_server_url}/board/")
        expect(page.locator(".wip")).to_have_text("WIP 1 / 2")

        # 1) drag & drop Task A into "In progress"
        page.drag_and_drop(f"#task-{self.a.pk}", '.column[data-status="in_progress"]')
        expect(self.column("in_progress").locator(f"#task-{self.a.pk}")).to_be_visible()
        expect(page.locator(".wip")).to_have_text("WIP 2 / 2")

        # 2) the limit is reached: starting Task B is refused and B stays in "To do"
        page.locator(f"#task-{self.b.pk} .move-in_progress").click()
        expect(page.locator(".toast.error")).to_contain_text("WIP limit reached")
        expect(self.column("todo").locator(f"#task-{self.b.pk}")).to_be_visible()

        # 3) finishing Task A (button) frees a slot, now B can start
        page.locator(f"#task-{self.a.pk} .move-done").click()
        expect(self.column("done").locator(f"#task-{self.a.pk}")).to_be_visible()
        expect(page.locator(f"#task-{self.a.pk} .badge")).to_have_text("✓ Done")
        page.locator(f"#task-{self.b.pk} .move-in_progress").click()
        expect(self.column("in_progress").locator(f"#task-{self.b.pk}")).to_be_visible()
        expect(page.locator(".wip")).to_have_text("WIP 2 / 2")

        # the database agrees with what the student sees
        statuses = dict(Task.objects.filter(owner=self.user).values_list("title", "status"))
        self.assertEqual(statuses, {"Task A": "done", "Task B": "in_progress", "Task C": "in_progress"})

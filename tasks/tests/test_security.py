"""NFR-01 Security: authentication, data isolation (no IDOR), CSRF, open redirects."""

from django.contrib.auth import get_user_model
from django.test import Client, TestCase
from django.urls import reverse

from tasks.models import Task
from tasks.tests.factories import PASSWORD, make_subject, make_task, make_user

PROTECTED_URLS = [
    "dashboard",
    "task_list",
    "task_create",
    "board",
    "calendar",
    "subject_list",
    "export_ics",
    "export_csv",
    "settings",
    "password_change",
]


class AuthenticationRequiredTests(TestCase):
    def test_every_page_redirects_anonymous_users_to_login(self):  # AC-01.4
        for name in PROTECTED_URLS:
            with self.subTest(url=name):
                url = reverse(name)
                response = self.client.get(url)
                self.assertRedirects(response, f"{reverse('login')}?next={url}", fetch_redirect_response=False)


class DataIsolationTests(TestCase):
    """Student B must never see or change student A's data - every attempt is a 404."""

    @classmethod
    def setUpTestData(cls):
        cls.alice = make_user("alice")
        cls.bob = make_user("bob")
        cls.subject = make_subject(cls.alice, name="Alice's subject")
        cls.task = make_task(cls.alice, title="Alice's secret task", subject=cls.subject)

    def setUp(self):
        self.client.force_login(self.bob)

    def test_get_foreign_objects_404(self):
        for url in [
            reverse("task_detail", args=[self.task.pk]),
            reverse("task_update", args=[self.task.pk]),
            reverse("task_delete", args=[self.task.pk]),
            reverse("subject_update", args=[self.subject.pk]),
            reverse("subject_delete", args=[self.subject.pk]),
        ]:
            with self.subTest(url=url):
                self.assertEqual(self.client.get(url).status_code, 404)

    def test_post_foreign_objects_404_and_unchanged(self):
        self.assertEqual(self.client.post(reverse("task_delete", args=[self.task.pk])).status_code, 404)
        self.assertEqual(self.client.post(reverse("task_toggle_done", args=[self.task.pk])).status_code, 404)
        self.assertEqual(
            self.client.post(reverse("task_update", args=[self.task.pk]), {"title": "hacked"}).status_code, 404
        )
        self.task.refresh_from_db()
        self.assertEqual((self.task.title, self.task.status), ("Alice's secret task", Task.Status.TODO))

    def test_lists_and_exports_do_not_leak(self):
        for name in ["task_list", "dashboard", "board", "calendar", "subject_list", "export_ics", "export_csv"]:
            with self.subTest(url=name):
                self.assertNotContains(self.client.get(reverse(name)), "Alice")

    def test_task_list_search_does_not_leak(self):
        response = self.client.get(reverse("task_list") + "?q=secret")
        self.assertEqual(response.context["page"].paginator.count, 0)


class CsrfTests(TestCase):
    def test_forms_require_csrf_token(self):
        client = Client(enforce_csrf_checks=True)
        user = make_user()
        client.force_login(user)
        response = client.post(reverse("subject_list"), {"name": "X", "color": "#257de0"})
        self.assertEqual(response.status_code, 403)

    def test_logout_requires_post(self):
        user = make_user()
        self.client.force_login(user)
        self.assertEqual(self.client.get(reverse("logout")).status_code, 405)


class PasswordStorageTests(TestCase):
    def test_password_is_hashed_with_pbkdf2(self):
        user = make_user()
        self.assertNotIn(PASSWORD, user.password)
        self.assertTrue(user.password.startswith("pbkdf2_sha256$"))

    def test_weak_password_rejected_at_signup(self):
        response = self.client.post(
            reverse("signup"),
            {"username": "weak", "email": "weak@example.com", "password1": "12345678", "password2": "12345678"},
        )
        self.assertEqual(response.status_code, 200)
        self.assertFalse(get_user_model().objects.filter(username="weak").exists())


class OpenRedirectTests(TestCase):
    def test_external_next_is_ignored(self):
        user = make_user()
        self.client.force_login(user)
        task = make_task(user)
        response = self.client.post(
            reverse("task_toggle_done", args=[task.pk]), {"next": "https://evil.example.com/phish"}
        )
        self.assertRedirects(response, task.get_absolute_url())


class AdminAccessTests(TestCase):
    def test_only_staff_can_open_admin(self):  # AC-13.1
        self.client.force_login(make_user())
        self.assertEqual(self.client.get("/admin/").status_code, 302)
        self.client.force_login(make_user(is_staff=True, is_superuser=True))
        self.assertEqual(self.client.get("/admin/").status_code, 200)
        self.assertEqual(self.client.get("/admin/tasks/task/").status_code, 200)


class SecurityHeaderTests(TestCase):
    def test_security_headers_present(self):  # NFR-01 (g)
        response = self.client.get(reverse("login"))
        self.assertEqual(response["X-Frame-Options"], "DENY")
        self.assertEqual(response["X-Content-Type-Options"], "nosniff")
        self.assertEqual(response["Referrer-Policy"], "same-origin")

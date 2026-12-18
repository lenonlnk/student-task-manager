"""US-01 registration & login, US-11 personal settings."""

from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from accounts.models import Profile, get_profile
from tasks.tests.factories import PASSWORD, make_user

VALID_SIGNUP = {
    "username": "newstudent",
    "email": "New.Student@Example.com",
    "password1": "Correct-Horse-77",
    "password2": "Correct-Horse-77",
}


class SignUpTests(TestCase):
    def test_signup_creates_account_logs_in_and_redirects(self):  # AC-01.1
        response = self.client.post(reverse("signup"), VALID_SIGNUP)
        self.assertRedirects(response, reverse("subject_list"))
        user = get_user_model().objects.get(username="newstudent")
        self.assertEqual(user.email, "new.student@example.com")
        self.assertEqual(int(self.client.session["_auth_user_id"]), user.pk)

    def test_profile_created_automatically(self):
        user = make_user()
        self.assertEqual(user.profile.wip_limit, Profile.DEFAULT_WIP_LIMIT)

    def test_duplicate_email_rejected(self):  # AC-01.2
        make_user(email="new.student@example.com")
        response = self.client.post(reverse("signup"), VALID_SIGNUP)
        self.assertContains(response, "already exists")
        self.assertFalse(get_user_model().objects.filter(username="newstudent").exists())

    def test_password_mismatch_rejected(self):
        data = dict(VALID_SIGNUP, password2="something-else-1")
        response = self.client.post(reverse("signup"), data)
        self.assertEqual(response.status_code, 200)
        self.assertFalse(get_user_model().objects.filter(username="newstudent").exists())

    def test_signup_page_redirects_logged_in_user(self):
        self.client.force_login(make_user())
        self.assertRedirects(self.client.get(reverse("signup")), reverse("dashboard"))

    def test_signup_page_renders(self):
        self.assertContains(self.client.get(reverse("signup")), "Create your account")


class LoginTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.user = make_user("lenon")

    def test_valid_login_redirects_to_dashboard(self):
        response = self.client.post(reverse("login"), {"username": "lenon", "password": PASSWORD})
        self.assertRedirects(response, reverse("dashboard"))

    def test_invalid_login_shows_error_and_denies_access(self):  # AC-01.3
        response = self.client.post(reverse("login"), {"username": "lenon", "password": "wrong-password"})
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Please enter a correct username and password")
        self.assertNotIn("_auth_user_id", self.client.session)

    def test_logout(self):
        self.client.force_login(self.user)
        response = self.client.post(reverse("logout"))
        self.assertRedirects(response, reverse("home"))
        self.assertNotIn("_auth_user_id", self.client.session)


class SettingsTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.user = make_user()

    def setUp(self):
        self.client.force_login(self.user)

    def test_settings_saved(self):  # AC-11.1
        response = self.client.post(reverse("settings"), {"wip_limit": 2, "weekly_capacity_hours": 15})
        self.assertRedirects(response, reverse("settings"))
        profile = get_profile(self.user)
        self.assertEqual((profile.wip_limit, profile.weekly_capacity_hours), (2, 15))

    def test_out_of_range_rejected(self):  # AC-11.2
        for data in (
            {"wip_limit": 0, "weekly_capacity_hours": 15},
            {"wip_limit": 11, "weekly_capacity_hours": 15},
            {"wip_limit": 3, "weekly_capacity_hours": 81},
        ):
            with self.subTest(data=data):
                response = self.client.post(reverse("settings"), data)
                self.assertEqual(response.status_code, 200)
                self.assertTrue(response.context["form"].errors)

    def test_get_profile_creates_missing_profile(self):
        Profile.objects.filter(user=self.user).delete()
        self.assertEqual(get_profile(self.user).wip_limit, Profile.DEFAULT_WIP_LIMIT)

    def test_password_change_flow(self):
        self.assertContains(self.client.get(reverse("password_change")), "Change password")
        response = self.client.post(
            reverse("password_change"),
            {"old_password": PASSWORD, "new_password1": "Brand-New-Pass-9", "new_password2": "Brand-New-Pass-9"},
        )
        self.assertRedirects(response, reverse("password_change_done"))
        self.assertContains(self.client.get(reverse("password_change_done")), "was changed")

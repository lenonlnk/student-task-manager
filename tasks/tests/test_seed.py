from io import StringIO

from django.contrib.auth import get_user_model
from django.core.management import CommandError, call_command
from django.test import TestCase, override_settings

from tasks.models import Task


class SeedDemoTests(TestCase):
    @override_settings(DEBUG=True)
    def test_seed_creates_accounts_and_is_repeatable(self):
        out = StringIO()
        call_command("seed_demo", stdout=out)
        call_command("seed_demo", stdout=out)  # running twice resets instead of duplicating
        User = get_user_model()
        demo = User.objects.get(username="demo")
        self.assertTrue(User.objects.get(username="admin").is_superuser)
        self.assertEqual(Task.objects.filter(owner=demo).count(), 17)
        self.assertTrue(Task.objects.filter(owner=demo).overdue().exists())
        self.assertEqual(Task.objects.filter(owner=demo).in_progress().count(), 2)
        self.assertIn("demo  / demo12345", out.getvalue())

    @override_settings(DEBUG=True)
    def test_no_admin_flag(self):
        call_command("seed_demo", "--no-admin", stdout=StringIO())
        self.assertFalse(get_user_model().objects.filter(username="admin").exists())

    @override_settings(DEBUG=False)
    def test_refuses_in_production(self):
        with self.assertRaises(CommandError):
            call_command("seed_demo", stdout=StringIO())

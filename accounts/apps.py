from django.apps import AppConfig


class AccountsConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "accounts"
    verbose_name = "Accounts & preferences"

    def ready(self):
        # Register signal handlers (creates a Profile for every new user).
        from accounts import signals  # noqa: F401

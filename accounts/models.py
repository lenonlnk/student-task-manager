"""User preferences that drive the personal Kanban policies (WIP limit, capacity)."""

from django.conf import settings
from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models


class Profile(models.Model):
    """One profile per user. Created automatically by a post_save signal."""

    DEFAULT_WIP_LIMIT = 3
    DEFAULT_WEEKLY_CAPACITY = 20

    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="profile")
    wip_limit = models.PositiveSmallIntegerField(
        "WIP limit for “In progress”",
        default=DEFAULT_WIP_LIMIT,
        validators=[MinValueValidator(1), MaxValueValidator(10)],
        help_text="Maximum number of tasks you allow yourself to work on at the same time (1–10).",
    )
    weekly_capacity_hours = models.PositiveSmallIntegerField(
        "Weekly study capacity (hours)",
        default=DEFAULT_WEEKLY_CAPACITY,
        validators=[MinValueValidator(1), MaxValueValidator(80)],
        help_text="How many hours per week you can realistically spend on study tasks (1–80).",
    )

    def __str__(self) -> str:
        return f"Profile of {self.user}"


def get_profile(user) -> Profile:
    """Return the user's profile, creating it if it does not exist yet."""
    profile, _ = Profile.objects.get_or_create(user=user)
    return profile

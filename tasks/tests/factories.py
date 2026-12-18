"""Tiny test-data helpers (no external factory library needed)."""

from datetime import timedelta
from itertools import count

from django.contrib.auth import get_user_model
from django.utils import timezone

from tasks.models import Subject, Task

_seq = count(1)
PASSWORD = "S3cure-pass-123"


def make_user(username=None, **extra):
    n = next(_seq)
    username = username or f"student{n}"
    return get_user_model().objects.create_user(
        username=username, email=extra.pop("email", f"{username}@example.com"), password=PASSWORD, **extra
    )


def make_subject(owner, name=None, color="#257de0"):
    return Subject.objects.create(owner=owner, name=name or f"Subject {next(_seq)}", color=color)


def make_task(owner, *, due_in=None, status=Task.Status.TODO, **fields):
    """Create a task; ``due_in`` = days from today (negative = overdue)."""
    if due_in is not None:
        fields["due_date"] = timezone.localdate() + timedelta(days=due_in)
    fields.setdefault("title", f"Task {next(_seq)}")
    return Task.objects.create(owner=owner, status=status, **fields)

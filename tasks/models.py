"""Domain model of the Student Task Manager.

* ``Subject`` - a course the student attends (e.g. "Databases"), with a colour.
* ``Task``    - a piece of study work (assignment, exam, project...) that moves
                through the Kanban workflow  To do -> In progress -> Done.

``started_at`` / ``completed_at`` are maintained automatically on every save so
that Kanban flow metrics (lead time, cycle time, throughput) can be computed.
"""

from datetime import timedelta

from django.conf import settings
from django.core.validators import MaxValueValidator, MinValueValidator, RegexValidator
from django.db import models
from django.db.models import F
from django.urls import reverse
from django.utils import timezone

HEX_COLOR_VALIDATOR = RegexValidator(regex=r"^#[0-9a-fA-F]{6}$", message="Enter a colour in the format #RRGGBB.")

# Fixed, colour-blind-checked categorical order. New subjects take the next
# colour in this order (never a random one) so a subject keeps its identity.
SUBJECT_PALETTE = [
    "#257de0",  # blue
    "#f47230",  # orange
    "#00b894",  # aqua
    "#f2a600",  # yellow
    "#ee7fac",  # magenta
    "#008a17",  # green
    "#6a4ce2",  # violet
    "#ec4647",  # red
]


def next_subject_color(user) -> str:
    """Pick the palette colour for the user's next subject (cycles after eight)."""
    count = Subject.objects.filter(owner=user).count()
    return SUBJECT_PALETTE[count % len(SUBJECT_PALETTE)]


class Subject(models.Model):
    owner = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="subjects")
    name = models.CharField(max_length=80)
    color = models.CharField(max_length=7, default=SUBJECT_PALETTE[0], validators=[HEX_COLOR_VALIDATOR])
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["name"]
        constraints = [models.UniqueConstraint(fields=["owner", "name"], name="unique_subject_name_per_owner")]

    def __str__(self) -> str:
        return self.name


class TaskQuerySet(models.QuerySet):
    """Reusable, readable query building blocks."""

    def for_user(self, user):
        return self.filter(owner=user)

    def open(self):
        return self.exclude(status=Task.Status.DONE)

    def done(self):
        return self.filter(status=Task.Status.DONE)

    def in_progress(self):
        return self.filter(status=Task.Status.IN_PROGRESS)

    def overdue(self, today=None):
        today = today or timezone.localdate()
        return self.open().filter(due_date__lt=today)

    def due_within(self, days: int, today=None):
        today = today or timezone.localdate()
        return self.open().filter(due_date__gte=today, due_date__lte=today + timedelta(days=days))

    def by_deadline(self):
        return self.order_by(F("due_date").asc(nulls_last=True), "-priority", "title")


class Task(models.Model):
    class Status(models.TextChoices):
        TODO = "todo", "To do"
        IN_PROGRESS = "in_progress", "In progress"
        DONE = "done", "Done"

    class Priority(models.IntegerChoices):
        LOW = 1, "Low"
        MEDIUM = 2, "Medium"
        HIGH = 3, "High"

    class Kind(models.TextChoices):
        ASSIGNMENT = "assignment", "Assignment"
        EXAM = "exam", "Exam"
        PROJECT = "project", "Project"
        LAB = "lab", "Lab / exercise"
        READING = "reading", "Reading"
        OTHER = "other", "Other"

    owner = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="tasks")
    subject = models.ForeignKey(Subject, on_delete=models.SET_NULL, null=True, blank=True, related_name="tasks")
    title = models.CharField(max_length=120)
    description = models.TextField(blank=True)
    kind = models.CharField("Type", max_length=20, choices=Kind.choices, default=Kind.ASSIGNMENT)
    priority = models.PositiveSmallIntegerField(choices=Priority.choices, default=Priority.MEDIUM)
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.TODO, db_index=True)
    due_date = models.DateField("Due date", null=True, blank=True, db_index=True)
    estimated_hours = models.PositiveSmallIntegerField(
        "Estimated effort (hours)",
        null=True,
        blank=True,
        validators=[MinValueValidator(1), MaxValueValidator(100)],
    )
    started_at = models.DateTimeField(null=True, blank=True, editable=False)
    completed_at = models.DateTimeField(null=True, blank=True, editable=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    objects = TaskQuerySet.as_manager()

    class Meta:
        ordering = [F("due_date").asc(nulls_last=True), "-priority", "title"]
        indexes = [
            models.Index(fields=["owner", "status"], name="task_owner_status_idx"),
            models.Index(fields=["owner", "due_date"], name="task_owner_due_idx"),
        ]

    def __str__(self) -> str:
        return self.title

    def save(self, *args, **kwargs):
        self.sync_status_timestamps()
        update_fields = kwargs.get("update_fields")
        if update_fields is not None and "status" in update_fields:
            kwargs["update_fields"] = set(update_fields) | {"started_at", "completed_at", "updated_at"}
        super().save(*args, **kwargs)

    def get_absolute_url(self) -> str:
        return reverse("task_detail", args=[self.pk])

    # --- Workflow timestamps -------------------------------------------------
    def sync_status_timestamps(self, now=None) -> None:
        """Keep started_at / completed_at consistent with the current status."""
        now = now or timezone.now()
        if self.status in (self.Status.IN_PROGRESS, self.Status.DONE) and self.started_at is None:
            self.started_at = now
        if self.status == self.Status.DONE:
            if self.completed_at is None:
                self.completed_at = now
        else:
            self.completed_at = None  # re-opened task

    # --- Derived information -------------------------------------------------
    @property
    def is_done(self) -> bool:
        return self.status == self.Status.DONE

    @property
    def days_until_due(self):
        """Whole days until the deadline (negative = overdue), or None without a deadline."""
        if self.due_date is None:
            return None
        return (self.due_date - timezone.localdate()).days

    @property
    def is_overdue(self) -> bool:
        days = self.days_until_due
        return days is not None and days < 0 and not self.is_done

    @property
    def is_due_soon(self) -> bool:
        days = self.days_until_due
        return days is not None and 0 <= days <= settings.DUE_SOON_DAYS and not self.is_done

    def deadline_badge(self) -> dict:
        """Text + style of the deadline badge (shared by templates and the JSON API).

        The label always carries the meaning, so colour is never the only cue.
        """
        days = self.days_until_due
        if self.is_done:
            return {"css": "good", "icon": "✓", "label": "Done"}
        if days is None:
            return {"css": "neutral", "icon": "", "label": "No deadline"}
        if days < 0:
            return {"css": "critical", "icon": "!", "label": f"Overdue by {-days} day{'s' if days != -1 else ''}"}
        if days == 0:
            return {"css": "warning", "icon": "⏰", "label": "Due today"}
        if days == 1:
            return {"css": "warning", "icon": "⏰", "label": "Due tomorrow"}
        if self.is_due_soon:
            return {"css": "warning", "icon": "⏰", "label": f"Due in {days} days"}
        return {"css": "neutral", "icon": "", "label": f"Due {self.due_date:%d %b}"}

    @property
    def lead_time(self):
        """Created -> Done (Kanban lead time)."""
        if self.completed_at is None:
            return None
        return self.completed_at - self.created_at

    @property
    def cycle_time(self):
        """Started -> Done (Kanban cycle time)."""
        if self.completed_at is None or self.started_at is None:
            return None
        return self.completed_at - self.started_at

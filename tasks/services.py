"""Business rules that are shared by the web forms and the JSON API.

Keeping the rules here (and not in views) means there is exactly one place that
decides whether a task may move - the board, the edit form and the API all use it.
"""

from dataclasses import dataclass

from accounts.models import get_profile
from tasks.models import Task


class WipLimitExceeded(Exception):
    """Raised when moving a task to "In progress" would break the user's WIP limit."""

    def __init__(self, limit: int, count: int):
        self.limit = limit
        self.count = count
        super().__init__(
            f"WIP limit reached: you already have {count} task(s) in progress "
            f"(limit {limit}). Finish or move a task back before starting a new one."
        )


class InvalidStatus(ValueError):
    """Raised for an unknown workflow status."""


@dataclass(frozen=True)
class WipState:
    count: int
    limit: int

    @property
    def at_limit(self) -> bool:
        return self.count >= self.limit

    @property
    def remaining(self) -> int:
        return max(self.limit - self.count, 0)


def wip_state(user) -> WipState:
    """How many tasks the user has in progress, and the personal limit."""
    count = Task.objects.for_user(user).in_progress().count()
    return WipState(count=count, limit=get_profile(user).wip_limit)


def ensure_wip_allows(user, new_status: str, task: Task | None = None) -> None:
    """Raise WipLimitExceeded if *task* may not enter *new_status*.

    Only a move INTO "In progress" can break the limit. A task that is already
    in progress never counts against itself, so editing its title is always fine
    (even if the user lowered the limit in the meantime).
    """
    if new_status != Task.Status.IN_PROGRESS:
        return
    in_progress = Task.objects.for_user(user).in_progress()
    if task is not None and task.pk:
        if in_progress.filter(pk=task.pk).exists():
            return
        in_progress = in_progress.exclude(pk=task.pk)
    limit = get_profile(user).wip_limit
    count = in_progress.count()
    if count >= limit:
        raise WipLimitExceeded(limit=limit, count=count)


def move_task(user, task: Task, new_status: str) -> Task:
    """Move *task* to *new_status*, enforcing the workflow rules. Returns the task."""
    if new_status not in Task.Status.values:
        raise InvalidStatus(f"Unknown status: {new_status!r}")
    if task.owner_id != user.pk:
        raise PermissionError("You can only move your own tasks.")
    if task.status == new_status:
        return task
    ensure_wip_allows(user, new_status, task)
    task.status = new_status
    task.save()
    return task

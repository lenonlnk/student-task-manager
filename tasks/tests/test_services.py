"""Business rules: the personal WIP limit (US-08, AC-08.3 / AC-08.4)."""

from django.test import TestCase

from accounts.models import get_profile
from tasks.models import Task
from tasks.services import (
    InvalidStatus,
    WipLimitExceeded,
    ensure_wip_allows,
    move_task,
    wip_state,
)
from tasks.tests.factories import make_task, make_user


class WipLimitTests(TestCase):
    def setUp(self):
        self.user = make_user()
        profile = get_profile(self.user)
        profile.wip_limit = 2
        profile.save()

    def fill_in_progress(self, n=2):
        return [make_task(self.user, status=Task.Status.IN_PROGRESS) for _ in range(n)]

    def test_can_start_while_below_limit(self):
        self.fill_in_progress(1)
        task = make_task(self.user)
        move_task(self.user, task, Task.Status.IN_PROGRESS)
        self.assertEqual(task.status, Task.Status.IN_PROGRESS)

    def test_cannot_start_when_limit_reached(self):  # AC-08.3
        self.fill_in_progress(2)
        task = make_task(self.user)
        with self.assertRaises(WipLimitExceeded) as ctx:
            move_task(self.user, task, Task.Status.IN_PROGRESS)
        self.assertEqual((ctx.exception.count, ctx.exception.limit), (2, 2))
        task.refresh_from_db()
        self.assertEqual(task.status, Task.Status.TODO, "a rejected move must not change the task")

    def test_moving_to_todo_or_done_is_never_limited(self):
        self.fill_in_progress(2)
        task = make_task(self.user)
        move_task(self.user, task, Task.Status.DONE)
        self.assertEqual(task.status, Task.Status.DONE)

    def test_task_already_in_progress_does_not_count_against_itself(self):  # AC-08.4
        """AC-08.4 - lowering the limit must not lock tasks that are already in progress."""
        tasks = self.fill_in_progress(2)
        profile = get_profile(self.user)
        profile.wip_limit = 1
        profile.save()
        ensure_wip_allows(self.user, Task.Status.IN_PROGRESS, tasks[0])  # no exception

    def test_other_students_work_does_not_count(self):
        other = make_user()
        for _ in range(5):
            make_task(other, status=Task.Status.IN_PROGRESS)
        task = make_task(self.user)
        move_task(self.user, task, Task.Status.IN_PROGRESS)
        self.assertEqual(wip_state(self.user).count, 1)

    def test_unknown_status_is_rejected(self):
        with self.assertRaises(InvalidStatus):
            move_task(self.user, make_task(self.user), "archived")

    def test_cannot_move_someone_elses_task(self):
        foreign = make_task(make_user())
        with self.assertRaises(PermissionError):
            move_task(self.user, foreign, Task.Status.DONE)

    def test_same_status_is_a_no_op(self):
        task = make_task(self.user)
        self.assertIs(move_task(self.user, task, Task.Status.TODO), task)

    def test_wip_state(self):
        self.fill_in_progress(2)
        state = wip_state(self.user)
        self.assertEqual((state.count, state.limit, state.at_limit, state.remaining), (2, 2, True, 0))

    def test_error_message_explains_what_to_do(self):
        self.fill_in_progress(2)
        with self.assertRaises(WipLimitExceeded) as ctx:
            ensure_wip_allows(self.user, Task.Status.IN_PROGRESS, make_task(self.user))
        self.assertIn("Finish or move a task back", str(ctx.exception))
